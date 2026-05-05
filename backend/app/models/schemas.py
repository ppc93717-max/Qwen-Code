from pydantic import BaseModel
from typing import Optional, Literal
from datetime import datetime

class NewsItem(BaseModel):
    title: str
    summary: str
    source: str
    url: str
    published_at: datetime
    sentiment: Literal["bullish", "bearish", "neutral"]
    eur_usd_impact: Optional[str] = None
    gbp_usd_impact: Optional[str] = None
    gold_impact: Optional[str] = None
    ai_analysis: Optional[str] = None

class ChatMessage(BaseModel):
    role: str
    content: str

class ChatRequest(BaseModel):
    messages: list[ChatMessage]

class MarketAnalysis(BaseModel):
    eur_usd: str
    gbp_usd: str
    gold: str
    overall_sentiment: str
    timestamp: datetime
