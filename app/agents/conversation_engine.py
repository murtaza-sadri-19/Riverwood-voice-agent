from app.services.llm_service import generate_reply
from app.agents.prompts import SYSTEM_PROMPT


class ConversationEngine:

    def __init__(self):
        self.history = []

    async def respond(self, user_input):

        self.history.append({
            "role": "user",
            "content": user_input
        })

        reply = await generate_reply(self.history)

        self.history.append({
            "role": "assistant",
            "content": reply
        })

        return reply