"""ReplyPilot AI - FastAPI Application"""
from fastapi import FastAPI, Depends, HTTPException, Header
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, ConfigDict
from typing import Optional, List
import os

from .middleware.rate_limit import RateLimiter
from .providers.mock import MockAIProvider
from .providers.base import AIProvider

app = FastAPI(
    title="ReplyPilot AI",
    version="1.0.0",
    description="AI Business Communication and Enquiry Intelligence API"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Rate limiter
@app.middleware("http")
async def rate_limit_middleware(request, call_next):
    return await RateLimiter().middleware(request, call_next)

# AI Provider
ai_provider: AIProvider = MockAIProvider()

# Schemas
class MessageRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    message: str

class MessageResponse(BaseModel):
    success: bool
    data: dict

# Routes
@app.post("/api/v1/classify")
async def classify_enquiry(req: MessageRequest, api_key: Optional[str] = Header(None)):
    if not api_key:
        raise HTTPException(401, "API key required")
    result = await ai_provider.classify_enquiry(req.message)
    return MessageResponse(success=True, data=result)

@app.post("/api/v1/draft-reply")
async def draft_reply(req: MessageRequest, api_key: Optional[str] = Header(None)):
    if not api_key:
        raise HTTPException(401, "API key required")
    result = await ai_provider.draft_reply(req.message)
    return MessageResponse(success=True, data=result)

@app.post("/api/v1/rewrite")
async def rewrite_text(req: MessageRequest, api_key: Optional[str] = Header(None)):
    if not api_key:
        raise HTTPException(401, "API key required")
    result = await ai_provider.rewrite(req.message)
    return MessageResponse(success=True, data=result)

@app.post("/api/v1/extract-lead")
async def extract_lead(req: MessageRequest, api_key: Optional[str] = Header(None)):
    if not api_key:
        raise HTTPException(401, "API key required")
    result = await ai_provider.extract_lead(req.message)
    return MessageResponse(success=True, data=result)

@app.post("/api/v1/summarize")
async def summarize_conversation(req: MessageRequest, api_key: Optional[str] = Header(None)):
    if not api_key:
        raise HTTPException(401, "API key required")
    result = await ai_provider.summarize(req.message)
    return MessageResponse(success=True, data=result)

@app.post("/api/v1/detect-language")
async def detect_language(req: MessageRequest, api_key: Optional[str] = Header(None)):
    if not api_key:
        raise HTTPException(401, "API key required")
    result = await ai_provider.detect_language(req.message)
    return MessageResponse(success=True, data=result)

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "ReplyPilot AI"}

@app.get("/")
async def root():
    return {"message": "ReplyPilot AI API", "version": "1.0.0", "docs": "/docs"}