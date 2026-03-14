from fastapi import FastAPI
from app.api.routes import router
from app.api.twilio_webhook import twilio_router

app = FastAPI(title="Riverwood AI Voice Agent")

app.include_router(router)
app.include_router(twilio_router)

@app.get("/")
def health():
    return {"status": "running"}