const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

export const apiService = {
  async fetchNews() {
    const response = await fetch(`${API_BASE_URL}/api/news`);
    if (!response.ok) throw new Error('Failed to fetch news');
    return response.json();
  },

  async sendMessage(messages) {
    const response = await fetch(`${API_BASE_URL}/api/chat`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ messages }),
    });
    if (!response.ok) throw new Error('Failed to send message');
    return response.json();
  },

  async fetchMarketAnalysis() {
    const response = await fetch(`${API_BASE_URL}/api/market-analysis`);
    if (!response.ok) throw new Error('Failed to fetch market analysis');
    return response.json();
  },
};
