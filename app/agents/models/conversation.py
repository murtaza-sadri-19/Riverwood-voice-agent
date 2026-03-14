from pydantic import BaseModel


class ConversationMessage(BaseModel):

    phone: str
    role: str
    message: str