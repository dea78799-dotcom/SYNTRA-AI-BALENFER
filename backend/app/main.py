from fastapi import FastAPI, HTTPException
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict, Field
from typing import Literal
from uuid import UUID, uuid4

from .config import get_settings
from .provider_registry import create_provider

VERSION = "0.4.0"
settings = get_settings()

app = FastAPI(
    title="SYNTRA AI BALENFER API",
    version=VERSION,
    description="Versioned prototype API with provider isolation, privacy-conscious validation, and ephemeral chat session IDs.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=list(settings.allowed_origins),
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)

# Only the deterministic demo adapter is available in this milestone.
# Real model providers remain disabled and are not contacted.
try:
    provider = create_provider(
        settings.ai_provider,
        real_providers_enabled=settings.real_providers_enabled,
    )
except ValueError as exc:
    raise RuntimeError(f"Invalid AI provider configuration: {exc}") from exc


class ChatRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    message: str = Field(
        min_length=1,
        max_length=4000,
        description="User message, trimmed and limited to 4,000 characters.",
    )
    mode: Literal["general", "coding", "study"] = "general"
    session_id: UUID | None = Field(
        default=None,
        description="Optional client session identifier. It is not an authentication token.",
    )


class ChatResponse(BaseModel):
    reply: str
    provider: str
    demo: bool
    session_id: str


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request, exc: RequestValidationError):
    # Do not echo submitted values in validation responses.
    safe_errors = [
        {
            "loc": list(error.get("loc", ())),
            "msg": error.get("msg", "Invalid value"),
            "type": error.get("type", "value_error"),
        }
        for error in exc.errors()
    ]
    return JSONResponse(status_code=422, content={"detail": safe_errors})


@app.get("/")
def root():
    return {
        "name": "SYNTRA AI BALENFER",
        "version": VERSION,
        "provider": provider.name,
        "demo": provider.is_demo,
    }


@app.get("/health")
def health():
    return {
        "status": "ok",
        "version": VERSION,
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
            session_id=str(payload.session_id or uuid4()),
        )
    except Exception:
        # Do not return internal exception details or submitted content.
        raise HTTPException(
            status_code=503,
            detail="AI service temporarily unavailable",
        )
