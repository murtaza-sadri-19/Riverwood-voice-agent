from fastapi import APIRouter, Request
from twilio.twiml.voice_response import VoiceResponse

router = APIRouter()

@router.post("/voice")
async def voice():

    response = VoiceResponse()

    response.say(
        "Hello, this is Priya calling from Riverwood Estate."
        "We wanted to share a quick update about construction progress."
    )

    response.gather(
        input="speech",
        action="/process_speech"
    )

    return str(response)