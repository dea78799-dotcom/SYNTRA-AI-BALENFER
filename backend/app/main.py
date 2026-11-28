from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Literal

from .config import get_settings
from .provider_registry import create_provider

settings = get_settings()

app = FastAPI(
    title="SYNTRA AI BALENFER API",
    version="0.2.1",
    description="Prototype API with provider isolation and cost-control foundations.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=list(settings.allowed_origins),
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)

# The registry currently permits only the deterministic demo adapter.
# Real provider adapters are not implemented or enabled in this milestone.
try:
    provider = create_provider(
        settings.ai_provider,
        real_providers_enabled=settings.real_providers_enabled,
    )
except ValueError as exc:
    raise RuntimeError(f"Invalid AI provider configuration: {exc}") from exc


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=4000)
    mode: Literal["general", "coding", "study"] = "general"


class ChatResponse(BaseModel):
    reply: str
    provider: str
    demo: bool


@app.get("/")
def root():
    return {
        "name": "SYNTRA AI BALENFER",
        "version": "0.2.1",
        "provider": provider.name,
        "demo": provider.is_demo,
    }


@app.get("/health")
def health():
    return {
        "status": "ok",
        "version": "0.2.1",
        "provider": provider.name,
        "demo": provider.is_demo,
    }


@app.post("/api/v1/chat", response_model=ChatResponse)
def chat(payload: ChatRequest):
    try:
        reply = provider.reply(payload.message, payload.mode)
        return ChatResponse(
            reply=reply,
            provider=provider.name,
            demo=provider.is_demo,
        )
    except Exception:
        # Do not return internal exception details or submitted content.
        raise HTTPException(
            status_code=503,
            detail="AI service temporarily unavailable",
        )
