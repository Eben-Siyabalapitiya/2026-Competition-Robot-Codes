"""Report local Gemini configuration without making an API request."""
from gemini_control import api_key

def status():
    try:
        api_key()
    except ValueError as exc:
        return {'gemini': str(exc), 'configured': False}
    return {'gemini': 'Key configured', 'configured': True}
