from fastapi import APIRouter
from twilio.twiml.voice_response import VoiceResponse
from app.agents.conversation_engine import ConversationEngine

router = APIRouter()

engine = ConversationEngine()


@router.post("/process_speech")
async def process_speech(SpeechResult: str = ""):

    reply = await engine.respond(SpeechResult)

    response = VoiceResponse()
    response.say(reply)

    return str(response)