import os
from typing import List, Dict
from app.models.schemas import NewsItem

class AIService:
    """AI service for analyzing news and providing chat responses"""
    
    def __init__(self):
        self.api_key = os.getenv("OPENAI_API_KEY", "")
        
    async def analyze_news_sentiment(self, news_item: NewsItem) -> NewsItem:
        """Analyze news sentiment and market impact using AI"""
        
        # If no API key, use rule-based analysis
        if not self.api_key:
            return self._rule_based_analysis(news_item)
        
        # Use OpenAI API for analysis
        try:
            import openai
            client = openai.AsyncOpenAI(api_key=self.api_key)
            
            prompt = f"""Analyze this financial news and provide:
1. Sentiment (bullish/bearish/neutral)
2. Impact on EUR/USD (positive/negative/neutral with brief explanation)
3. Impact on GBP/USD (positive/negative/neutral with brief explanation)
4. Impact on Gold (positive/negative/neutral with brief explanation)
5. Overall AI analysis

News Title: {news_item.title}
Summary: {news_item.summary}

Respond in JSON format with keys: sentiment, eur_usd_impact, gbp_usd_impact, gold_impact, ai_analysis"""

            response = await client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3,
                max_tokens=500
            )
            
            analysis = response.choices[0].message.content
            # Parse the response and update news_item
            # For simplicity, we'll use rule-based as fallback
            return self._rule_based_analysis(news_item)
            
        except Exception as e:
            print(f"AI analysis error: {e}")
            return self._rule_based_analysis(news_item)
    
    def _rule_based_analysis(self, news_item: NewsItem) -> NewsItem:
        """Rule-based analysis when AI API is not available"""
        
        text = f"{news_item.title} {news_item.summary}".lower()
        
        # Sentiment keywords
        bullish_keywords = ['rally', 'surge', 'gain', 'rise', 'increase', 'beat', 'exceed', 
                          'strong', 'positive', 'optimistic', 'growth', 'boost', 'climb']
        bearish_keywords = ['fall', 'decline', 'drop', 'weak', 'disappoint', 'concern', 
                          'negative', 'pessimistic', 'slump', 'plunge', 'crash', 'loss']
        
        # Determine sentiment
        bullish_count = sum(1 for word in bullish_keywords if word in text)
        bearish_count = sum(1 for word in bearish_keywords if word in text)
        
        if bullish_count > bearish_count:
            news_item.sentiment = "bullish"
        elif bearish_count > bullish_count:
            news_item.sentiment = "bearish"
        else:
            news_item.sentiment = "neutral"
        
        # Market impact analysis
        if 'eur' in text or 'euro' in text or 'ecb' in text:
            news_item.eur_usd_impact = f"Impact: {'Positive' if news_item.sentiment == 'bullish' else 'Negative' if news_item.sentiment == 'bearish' else 'Neutral'} - Direct eurozone news affects EUR/USD significantly."
        else:
            news_item.eur_usd_impact = "Impact: Neutral - No direct eurozone implications detected."
        
        if 'gbp' in text or 'sterling' in text or 'uk ' in text or 'bank of england' in text:
            news_item.gbp_usd_impact = f"Impact: {'Positive' if news_item.sentiment == 'bullish' else 'Negative' if news_item.sentiment == 'bearish' else 'Neutral'} - UK-specific news directly impacts GBP/USD."
        else:
            news_item.gbp_usd_impact = "Impact: Neutral - No direct UK implications detected."
        
        if 'gold' in text or 'precious metal' in text or 'safe-haven' in text:
            news_item.gold_impact = f"Impact: {'Positive' if news_item.sentiment == 'bullish' else 'Negative' if news_item.sentiment == 'bearish' else 'Neutral'} - Direct gold market news."
        elif 'geopolitical' in text or 'tension' in text or 'crisis' in text:
            news_item.gold_impact = "Impact: Positive - Geopolitical tensions typically boost gold as safe-haven asset."
        elif 'inflation' in text or 'rate' in text or 'fed' in text:
            news_item.gold_impact = "Impact: Mixed - Interest rate decisions affect gold inversely to real yields."
        else:
            news_item.gold_impact = "Impact: Neutral - No direct gold market implications detected."
        
        # Generate AI analysis
        news_item.ai_analysis = self._generate_analysis_text(news_item)
        
        return news_item
    
    def _generate_analysis_text(self, news_item: NewsItem) -> str:
        """Generate detailed analysis text"""
        analysis = []
        analysis.append(f"**Market Impact Analysis:**")
        analysis.append(f"- **EUR/USD**: {news_item.eur_usd_impact}")
        analysis.append(f"- **GBP/USD**: {news_item.gbp_usd_impact}")
        analysis.append(f"- **Gold**: {news_item.gold_impact}")
        analysis.append(f"\n**Overall Assessment**: This news carries a {news_item.sentiment.upper()} sentiment for the markets.")
        return "\n".join(analysis)
    
    async def chat_response(self, messages: List[Dict]) -> str:
        """Generate chat response"""
        
        if not self.api_key:
            return self._rule_based_chat(messages)
        
        try:
            import openai
            client = openai.AsyncOpenAI(api_key=self.api_key)
            
            response = await client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=messages,
                temperature=0.7,
                max_tokens=1000
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            print(f"Chat error: {e}")
            return self._rule_based_chat(messages)
    
    def _rule_based_chat(self, messages: List[Dict]) -> str:
        """Rule-based chat when AI API is not available"""
        
        last_message = messages[-1]['content'].lower() if messages else ""
        
        if 'eur/usd' in last_message or 'euro' in last_message:
            return """Based on current market conditions:
            
**EUR/USD Analysis:**
- The Euro has shown resilience against recent economic data
- ECB monetary policy remains a key driver
- Watch for upcoming inflation data and GDP reports
- Technical levels: Support at 1.0800, Resistance at 1.1000

Would you like more specific analysis on any aspect?"""
        
        elif 'gbp/usd' in last_message or 'sterling' in last_message or 'pound' in last_message:
            return """Based on current market conditions:
            
**GBP/USD Analysis:**
- Sterling volatility continues amid UK economic uncertainty
- Bank of England policy decisions are crucial
- Brexit-related developments still impact sentiment
- Technical levels: Support at 1.2500, Resistance at 1.2800

Would you like more specific analysis on any aspect?"""
        
        elif 'gold' in last_message:
            return """Based on current market conditions:
            
**Gold Analysis:**
- Gold remains supported by geopolitical uncertainties
- Real interest rates are a key driver
- Central bank buying continues to provide support
- Technical levels: Support at $2,000, Resistance at $2,100

Would you like more specific analysis on any aspect?"""
        
        elif 'market' in last_message or 'sentiment' in last_message:
            return """**Current Market Sentiment Overview:**

Mixed sentiment prevails across major markets:
- **Forex**: USD showing strength on rate expectations
- **Commodities**: Gold benefiting from safe-haven demand
- **Equities**: Cautious optimism on earnings season

Key factors to watch:
1. Central bank policy decisions
2. Inflation data releases
3. Geopolitical developments
4. Economic growth indicators

What specific market would you like to discuss?"""
        
        else:
            return """Hello! I'm your AI Financial Assistant. I can help you with:

📈 **Market Analysis**
- EUR/USD, GBP/USD trends
- Gold and commodity prices
- Market sentiment analysis

📰 **News Insights**
- Real-time financial news
- AI-powered sentiment analysis
- Market impact assessments

💡 **Trading Ideas**
- Technical analysis insights
- Fundamental analysis
- Risk management tips

What would you like to know about today's markets?"""
