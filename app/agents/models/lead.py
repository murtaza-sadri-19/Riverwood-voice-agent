from pydantic import BaseModel


class Lead(BaseModel):

    name: str
    phone: str
    interest: str | None = None