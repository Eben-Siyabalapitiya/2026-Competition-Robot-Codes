"""Gemini voice endpoints. No direct access to the robot."""
import io
import threading
import wave
from flask import Blueprint, jsonify, request, Response
from gemini_control import plan_text, transcribe_audio, spoken_reply

voice = Blueprint('voice', __name__)
busy = threading.Lock()
tts_busy = threading.Lock()
planner_busy = threading.Lock()

@voice.post('/api/voice/plan')
def gemini_plan():
    if not planner_busy.acquire(blocking=False):
        return jsonify(message='Gemini is already processing a request.'), 409
    try:
        text = (request.get_json(silent=True) or {}).get('text', '')
        return jsonify(plan_text(text))
    except ValueError as exc:
        return jsonify(message=str(exc)), 400
    finally:
        planner_busy.release()

@voice.post('/api/voice/speak')
def speak():
    text = (request.get_json(silent=True) or {}).get('text', '')
    if not isinstance(text, str) or not 1 <= len(text) <= 160:
        return jsonify(message='Spoken reply must be 1 to 160 characters.'), 400
    if not tts_busy.acquire(blocking=False):
        return jsonify(message='Speech output is busy.'), 409
    try:
        return Response(spoken_reply(text), mimetype='audio/wav', headers={'Cache-Control':'no-store'})
    except ValueError as exc:
        return jsonify(message=str(exc)), 503
    finally:
        tts_busy.release()

@voice.post('/api/voice/transcribe')
def transcribe():
    if not busy.acquire(blocking=False):
        return jsonify(message='Speech recognition is busy.'), 409
    try:
        data = request.stream.read(260001)
        if len(data) > 260000:
            return jsonify(message='Recording is too long.'), 400
        try:
            with wave.open(io.BytesIO(data)) as audio:
                n = audio.getnframes()
                if (audio.getnchannels(), audio.getsampwidth(), audio.getframerate()) != (1, 2, 16000) or not 0 < n <= 128000:
                    raise ValueError()
                frames = audio.readframes(n)
                if len(frames) != 2*n:
                    raise ValueError()
        except (ValueError, wave.Error, EOFError):
            return jsonify(message='Expected at most eight seconds of mono 16 kHz WAV.'), 400
        clean = io.BytesIO()
        with wave.open(clean, 'wb') as out:
            out.setparams((1, 2, 16000, n, 'NONE', 'NONE'))
            out.writeframes(frames)
        return jsonify(text=transcribe_audio(clean.getvalue()))
    except ValueError as exc:
        return jsonify(message=str(exc)), 503
    finally:
        busy.release()
