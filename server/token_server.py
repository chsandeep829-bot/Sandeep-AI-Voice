"""Small token service for the browser voice demo.

Keep this service on a trusted backend. Never expose LiveKit API credentials
to browser JavaScript or commit them to source control.
"""

import os
import re
import uuid
from datetime import timedelta

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from livekit import api
from pydantic import BaseModel, Field

load_dotenv(".env.local")

LIVEKIT_URL = os.getenv("LIVEKIT_URL", "").strip()
LIVEKIT_API_KEY = os.getenv("LIVEKIT_API_KEY", "").strip()
LIVEKIT_API_SECRET = os.getenv("LIVEKIT_API_SECRET", "").strip()
FRONTEND_ORIGIN = os.getenv("FRONTEND_ORIGIN", "http://localhost:5173").strip()

app = FastAPI(title="Sandeep AI Voice Token Service", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[FRONTEND_ORIGIN],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)


class TokenRequest(BaseModel):
    room_name: str = Field(min_length=3, max_length=64, pattern=r"^[a-zA-Z0-9_-]+$")
    display_name: str = Field(default="Guest", min_length=1, max_length=40)


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok", "service": "sandeep-ai-voice-token"}


@app.post("/api/token")
async def create_token(request: TokenRequest) -> dict[str, str]:
    if not LIVEKIT_URL or not LIVEKIT_API_KEY or not LIVEKIT_API_SECRET:
        raise HTTPException(
            status_code=503,
            detail="LiveKit server credentials are not configured.",
        )

    safe_name = re.sub(r"[^a-zA-Z0-9 _.-]", "", request.display_name).strip() or "Guest"
    identity = f"web-{uuid.uuid4().hex[:12]}"

    token = (
        api.AccessToken(LIVEKIT_API_KEY, LIVEKIT_API_SECRET)
        .with_identity(identity)
        .with_name(safe_name)
        .with_ttl(timedelta(minutes=15))
        .with_grants(
            api.VideoGrants(
                room_join=True,
                room=request.room_name,
                can_publish=True,
                can_subscribe=True,
            )
        )
    )

    return {
        "server_url": LIVEKIT_URL,
        "participant_token": token.to_jwt(),
        "room_name": request.room_name,
    }


# Serve the browser UI from the same origin as the token API.
app.mount("/", StaticFiles(directory="web", html=True), name="web")
