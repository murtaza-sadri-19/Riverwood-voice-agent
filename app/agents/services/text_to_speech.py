def build_voice_response(text: str, voice="alice"):
    """
    Returns parameters used for Twilio speech synthesis.
    """
    return {
        "text": text,
        "voice": voice,
        "language": "en-IN"
    }