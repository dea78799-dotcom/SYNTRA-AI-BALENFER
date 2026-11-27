from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Literal
import os

from .providers import DemoProvider, AIProvider

app = FastAPI(
    title="SYNTRA AI BALENFER API",
    version="0.1.0",
    description="Initial API scaffold for SYNTRA AI BALENFER."
)

origins = [
    item.strip()
    for item in os.getenv(
        "ALLOWED_ORIGINS",
        "http://localhost:5500,http://127.0.0.1:5500"
    ).split(",")
    if item.strip()
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)

# Replace with a real provider implementation in a later milestone.
provider: AIProvider = DemoProvider()


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=4000)
    mode: Literal["general", "coding", "study"] = "general"


class ChatResponse(BaseModel):
    reply: str
    provider: str
    demo: bool


@app.get("/")
def root():
    return {"name": "SYNTRA AI BALENFER", "version": "0.1.0"}


@app.get("/health")
def health():
    return {"status": "ok", "version": "0.1.0"}


@app.post("/api/v1/chat", response_model=ChatResponse)
def chat(payload: ChatRequest):
    try:
        reply = provider.reply(payload.message, payload.mode)
        return ChatResponse(
            reply=reply,
            provider=provider.name,
            demo=provider.is_demo
        )
    except Exception:
        # Avoid returning internal exception details to clients.
        raise HTTPException(status_code=503, detail="AI service temporarily unavailable")
