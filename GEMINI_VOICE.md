# Gemini voice and text

Open MiniBot Auto or run the project Python environment with `python auto_panel.py`.
Choose the outgoing MiniBot-Control Bluetooth port and connect. The robot starts disabled.
Manual driving and routes work without a Gemini key.

Set `GEMINI_API_KEY` in the server environment or save just the key in `~/MiniBot/gemini.key` outside the repository. Restart the panel after changing the environment.
Do not put the key in the webpage or commit it. The server reads the key for each request.

The browser starts with the microphone off. Typed commands go to Google Gemini. Turning voice on sends short microphone clips to Gemini for transcription. The server sends the transcript to Gemini for planning and checks each plan locally. Optional spoken replies use Gemini speech generation. Network access and API quota are required. Camera frames stay on the laptop.

The default models are `gemini-3.5-flash-lite` and `gemini-3.8-flash-lite-tts`. Override them with `MINIBOT_GEMINI_MODEL` and `MINIBOT_GEMINI_TTS_MODEL`.

Use the STOP button to disable immediately. A typed stop bypasses the planner. A spoken stop needs transcription first and may be delayed or missed.

Examples:

- “Back up a little, then turn left for half a second.”
- “Turn right for one second, go back for three seconds, repeat twice.”
- “Show a blue snake pattern on all your lights.”
- “Make the lights breathe purple.”
- “Show a rainbow light show.”
- “Restore your status lights.”
- “What can you do?”
- “Stop.”

Movement requires the user to Enable first. Model plans allow 6 actions per cycle, 1–3 cycles, at most 12 expanded steps, and at most 10 seconds of movement overall. Each move lasts 0.25–5 seconds at existing manual speed. Indefinite repeats are unsupported. STOP, Voice OFF, other panel controls, tab hiding and window blur cancel remaining steps. A failed command aborts the sequence. Connection and firmware manual timeouts remain active.

The firmware exposes light commands 10–16 and reports `lights` and `light_patterns` capabilities. These commands control both installed FastLED arrays. Effects: solid, blink, snake, chase, rainbow and breathe. Custom lights expire after 15 seconds; disabled always restores red. Blinking flashes for 2 seconds and then holds the color. Patterns run without blocking the motor loop. Servo accessory ports remain disabled.

Gemini proposes plans; logs distinguish the proposal, accepted movement requests, and stop commands. Software acceptance is not proof of physical movement. Test with wheels lifted before a floor run. Speech and cloud processing add latency, so use the panel STOP button for immediate intervention.
