import os
import httpx
from typing import List, Dict, Any
from datetime import datetime
from app.models.schemas import NewsItem

class NewsService:
    """Service to fetch financial news from external APIs"""
    
    def __init__(self):
        self.api_key = os.getenv("NEWS_API_KEY", "")
        self.base_url = "https://newsapi.org/v2"
        
    async def fetch_financial_news(self) -> List[NewsItem]:
        """Fetch latest financial news"""
        # Using NewsAPI for demonstration (free tier available)
        # In production, use a paid financial news API like Financial Modeling Prep, Alpha Vantage, etc.
        
        headers = {
            "X-Api-Key": self.api_key
        } if self.api_key else {}
        
        # If no API key, return demo data
        if not self.api_key:
            return self._get_demo_news()
        
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{self.base_url}/everything",
                    params={
                        "q": "forex OR EUR/USD OR GBP/USD OR gold OR financial markets",
                        "language": "en",
                        "sortBy": "publishedAt",
                        "pageSize": 20
                    },
                    headers=headers,
                    timeout=10.0
                )
                response.raise_for_status()
                data = response.json()
                
                news_items = []
                for article in data.get("articles", [])[:15]:
                    news_items.append(NewsItem(
                        title=article.get("title", "No title"),
                        summary=article.get("description", "No description") or "No description available",
                        source=article.get("source", {}).get("name", "Unknown"),
                        url=article.get("url", "#"),
                        published_at=datetime.fromisoformat(article.get("publishedAt", "").replace("Z", "+00:00")),
                        sentiment="neutral"  # Will be analyzed by AI service
                    ))
                return news_items
        except Exception as e:
            print(f"Error fetching news: {e}")
            return self._get_demo_news()
    
    def _get_demo_news(self) -> List[NewsItem]:
        """Return demo news when API key is not available"""
        now = datetime.utcnow()
        return [
            NewsItem(
                title="Federal Reserve Signals Potential Rate Cut in Q2 2024",
                summary="The Federal Reserve indicated it may begin cutting interest rates in the second quarter of 2024 as inflation shows signs of cooling. Markets reacted positively to the dovish tone.",
                source="Financial Times",
                url="https://example.com/news/1",
                published_at=now,
                sentiment="bullish"
            ),
            NewsItem(
                title="EUR/USD Rallies on Strong Eurozone Manufacturing Data",
                summary="Eurozone manufacturing PMI exceeded expectations, rising to 48.5 from 47.9, boosting the euro against major currencies including the US dollar.",
                source="Reuters",
                url="https://example.com/news/2",
                published_at=now,
                sentiment="bullish"
            ),
            NewsItem(
                title="Gold Prices Surge Amid Geopolitical Tensions",
                summary="Gold futures climbed to $2,050 per ounce as investors seek safe-haven assets amid escalating tensions in the Middle East.",
                source="Bloomberg",
                url="https://example.com/news/3",
                published_at=now,
                sentiment="bullish"
            ),
            NewsItem(
                title="GBP Weakens After UK Inflation Data Disappoints",
                summary="UK inflation fell more than expected to 3.8%, raising concerns about the Bank of England's monetary policy stance and weakening sterling.",
                source="CNBC",
                url="https://example.com/news/4",
                published_at=now,
                sentiment="bearish"
            ),
            NewsItem(
                title="US Dollar Index Holds Steady Ahead of Jobs Report",
                summary="The DXY index remained stable as traders await the non-farm payrolls report due Friday, which could influence Fed policy decisions.",
                source="MarketWatch",
                url="https://example.com/news/5",
                published_at=now,
                sentiment="neutral"
            ),
            NewsItem(
                title="ECB President Lagarde: Rates to Remain Restrictive",
                summary="European Central Bank President Christine Lagarde emphasized that interest rates will stay at restrictive levels until inflation targets are met.",
                source="Wall Street Journal",
                url="https://example.com/news/6",
                published_at=now,
                sentiment="bearish"
            ),
            NewsItem(
                title="Chinese Economic Data Boosts Risk Sentiment",
                summary="Better-than-expected Chinese GDP growth lifted risk appetite globally, benefiting commodity currencies and emerging markets.",
                source="Financial Times",
                url="https://example.com/news/7",
                published_at=now,
                sentiment="bullish"
            ),
            NewsItem(
                title="Oil Prices Decline on Demand Concerns",
                summary="Crude oil prices fell 2% as weak demand forecasts from major economies offset supply disruption fears.",
                source="Reuters",
                url="https://example.com/news/8",
                published_at=now,
                sentiment="bearish"
            )
        ]
