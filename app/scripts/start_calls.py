from app.services.call_service import start_call

customers = [
    "+919876543210",
    "+919876543211",
    "+919876543212"
]

for phone in customers:
    sid = start_call(phone)
    print("Calling", phone, sid)