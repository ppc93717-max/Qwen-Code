from fastapi import APIRouter, HTTPException
from typing import List
from app.models.schemas import NewsItem, ChatRequest, MarketAnalysis
from app.services.news_service import NewsService
from app.services.ai_service import AIService
from datetime import datetime

router = APIRouter()

news_service = NewsService()
ai_service = AIService()

@router.get("/news", response_model=List[NewsItem])
async def get_news():
    """Get latest financial news with AI analysis"""
    try:
        news_items = await news_service.fetch_financial_news()
        
        # Analyze each news item with AI
        analyzed_news = []
        for news in news_items:
            analyzed = await ai_service.analyze_news_sentiment(news)
            analyzed_news.append(analyzed)
        
        return analyzed_news
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/chat")
async def chat(request: ChatRequest):
    """Chat with AI financial assistant"""
    try:
        messages = [{"role": msg.role, "content": msg.content} for msg in request.messages]
        response = await ai_service.chat_response(messages)
        return {"response": response}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/market-analysis", response_model=MarketAnalysis)
async def get_market_analysis():
    """Get current market analysis summary"""
    try:
        news_items = await news_service.fetch_financial_news()
        
        # Analyze sentiment across all news
        bullish_count = sum(1 for n in news_items if n.sentiment == "bullish")
        bearish_count = sum(1 for n in news_items if n.sentiment == "bearish")
        
        if bullish_count > bearish_count:
            overall_sentiment = "Bullish"
        elif bearish_count > bullish_count:
            overall_sentiment = "Bearish"
        else:
            overall_sentiment = "Neutral"
        
        return MarketAnalysis(
            eur_usd="EUR/USD showing mixed signals. ECB policy decisions and Eurozone economic data remain key drivers. Watch for breaks above 1.1000 for bullish continuation.",
            gbp_usd="GBP/USD under pressure from UK economic uncertainty. Bank of England stance and inflation data will be crucial. Support at 1.2500 level.",
            gold="Gold benefiting from safe-haven demand amid geopolitical tensions. Key resistance at $2,100, support at $2,000.",
            overall_sentiment=overall_sentiment,
            timestamp=datetime.utcnow()
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
