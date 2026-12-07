import logging
import os
import time

from fastapi import FastAPI, HTTPException
from google import genai
from google.genai import types
from pydantic import BaseModel, Field

PROJECT_ID = os.environ["PROJECT_ID"]
VERTEX_LOCATION = os.getenv("VERTEX_LOCATION", "us-east1")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
SYSTEM_PROMPT = os.getenv("SYSTEM_PROMPT", "You are a concise DevOps assistant. Answer in under 120 words.")

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger("agent-api")

client = genai.Client(vertexai=True, project=PROJECT_ID, location=VERTEX_LOCATION)
app = FastAPI(title="agent-api", version="0.1.0")


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=4000)


class ChatResponse(BaseModel):
    reply: str
    model: str
    latency_ms: int
    input_tokens: int | None = None
    output_tokens: int | None = None


@app.get("/healthz")
async def healthz():
    return {"status": "ok"}


@app.post("/v1/chat", response_model=ChatResponse)
async def chat(req: ChatRequest):
    start = time.perf_counter()
    try:
        resp = await client.aio.models.generate_content(
            model=GEMINI_MODEL,
            contents=req.message,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
                temperature=0.3,
                max_output_tokens=512,
                thinking_config=types.ThinkingConfig(thinking_budget=0),
            ),
        )
    except Exception as e:
        log.exception("gemini call failed")
        raise HTTPException(status_code=502, detail=f"Gemini call failed: {type(e).__name__}")

    latency_ms = int((time.perf_counter() - start) * 1000)
    usage = resp.usage_metadata
    in_tok = usage.prompt_token_count if usage else None
    out_tok = usage.candidates_token_count if usage else None
    log.info("chat ok model=%s latency_ms=%d in=%s out=%s", GEMINI_MODEL, latency_ms, in_tok, out_tok)
    return ChatResponse(reply=resp.text or "", model=GEMINI_MODEL,
                        latency_ms=latency_ms, input_tokens=in_tok, output_tokens=out_tok)
                        