from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import asyncio
from datetime import datetime

from app.api.routes import router
from app.services.news_service import NewsService
from app.services.ai_service import AIService
from app.services.websocket_manager import manager

app = FastAPI(
    title="AI Financial News API",
    description="Real-time financial news with AI analysis",
    version="1.0.0"
)

# CORS middleware for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routes
app.include_router(router, prefix="/api")

# Background task to push news updates via WebSocket
async def news_update_background():
    """Periodically fetch and broadcast news updates"""
    news_service = NewsService()
    ai_service = AIService()
    
    while True:
        try:
            # Fetch new news
            news_items = await news_service.fetch_financial_news()
            
            # Analyze first few items
            for news in news_items[:3]:
                analyzed = await ai_service.analyze_news_sentiment(news)
                
                # Broadcast to all connected clients
                await manager.broadcast({
                    "type": "news_update",
                    "data": {
                        "title": analyzed.title,
                        "summary": analyzed.summary,
                        "sentiment": analyzed.sentiment,
                        "eur_usd_impact": analyzed.eur_usd_impact,
                        "gbp_usd_impact": analyzed.gbp_usd_impact,
                        "gold_impact": analyzed.gold_impact,
                        "timestamp": datetime.utcnow().isoformat()
                    }
                })
            
            # Wait 5 minutes before next update
            await asyncio.sleep(300)
        except Exception as e:
            print(f"Background task error: {e}")
            await asyncio.sleep(60)

@app.on_event("startup")
async def startup_event():
    """Start background tasks on application startup"""
    asyncio.create_task(news_update_background())

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    """WebSocket endpoint for real-time updates"""
    await manager.connect(websocket)
    try:
        while True:
            # Keep connection alive, receive messages if any
            data = await websocket.receive_text()
            # Could handle client messages here
    except WebSocketDisconnect:
        manager.disconnect(websocket)

@app.get("/")
async def root():
    return {"message": "AI Financial News API is running", "version": "1.0.0"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "timestamp": datetime.utcnow().isoformat()}
