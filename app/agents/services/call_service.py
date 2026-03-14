from twilio.rest import Client
from app.config import TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, TWILIO_PHONE_NUMBER, BASE_URL

client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)


def start_call(phone):

    call = client.calls.create(
        to=phone,
        from_=TWILIO_PHONE_NUMBER,
        url=f"{BASE_URL}/voice"
    )

    return call.sid