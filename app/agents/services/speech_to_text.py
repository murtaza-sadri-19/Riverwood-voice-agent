def transcribe_speech(twilio_payload: dict):
    """
    Extracts speech result from Twilio webhook payload.
    """
    return twilio_payload.get("SpeechResult", "")