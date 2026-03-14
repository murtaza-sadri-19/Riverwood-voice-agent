from openai import OpenAI
from app.config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)


async def generate_reply(history):

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=history
    )

    return response.choices[0].message.content