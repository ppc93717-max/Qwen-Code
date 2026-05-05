import React, { useState, useEffect } from 'react';
import NewsCard from '../components/NewsCard';
import SentimentBadge from '../components/SentimentBadge';
import { RefreshCw, TrendingUp, TrendingDown, Activity } from 'lucide-react';

const HomePage = () => {
  const [news, setNews] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [filter, setFilter] = useState('all');

  const fetchNews = async () => {
    try {
      setLoading(true);
      const response = await fetch('http://localhost:8000/api/news');
      if (!response.ok) throw new Error('Failed to fetch news');
      const data = await response.json();
      setNews(data);
      setError(null);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchNews();
  }, []);

  const filteredNews = filter === 'all' 
    ? news 
    : news.filter(n => n.sentiment === filter);

  const sentimentCounts = {
    bullish: news.filter(n => n.sentiment === 'bullish').length,
    bearish: news.filter(n => n.sentiment === 'bearish').length,
    neutral: news.filter(n => n.sentiment === 'neutral').length,
  };

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
          <h1 className="text-3xl font-bold text-white mb-2">Financial News Dashboard</h1>
          <p className="text-slate-400">Real-time news with AI-powered market analysis</p>
        </div>
        <button
          onClick={fetchNews}
          disabled={loading}
          className="flex items-center gap-2 bg-blue-500 hover:bg-blue-600 disabled:bg-slate-700 text-white px-6 py-3 rounded-xl transition-colors"
        >
          <RefreshCw className={`w-5 h-5 ${loading ? 'animate-spin' : ''}`} />
          Refresh
        </button>
      </div>

      {/* Sentiment Overview */}
      <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
        <div className="bg-green-500/10 border border-green-500/30 rounded-xl p-4">
          <div className="flex items-center gap-3">
            <TrendingUp className="w-8 h-8 text-green-400" />
            <div>
              <p className="text-green-400 text-sm font-medium">Bullish</p>
              <p className="text-2xl font-bold text-white">{sentimentCounts.bullish}</p>
            </div>
          </div>
        </div>
        <div className="bg-red-500/10 border border-red-500/30 rounded-xl p-4">
          <div className="flex items-center gap-3">
            <TrendingDown className="w-8 h-8 text-red-400" />
            <div>
              <p className="text-red-400 text-sm font-medium">Bearish</p>
              <p className="text-2xl font-bold text-white">{sentimentCounts.bearish}</p>
            </div>
          </div>
        </div>
        <div className="bg-gray-500/10 border border-gray-500/30 rounded-xl p-4">
          <div className="flex items-center gap-3">
            <Activity className="w-8 h-8 text-gray-400" />
            <div>
              <p className="text-gray-400 text-sm font-medium">Neutral</p>
              <p className="text-2xl font-bold text-white">{sentimentCounts.neutral}</p>
            </div>
          </div>
        </div>
      </div>

      {/* Filter Tabs */}
      <div className="flex gap-2 overflow-x-auto pb-2">
        {[
          { value: 'all', label: 'All News', count: news.length },
          { value: 'bullish', label: 'Bullish', count: sentimentCounts.bullish },
          { value: 'bearish', label: 'Bearish', count: sentimentCounts.bearish },
          { value: 'neutral', label: 'Neutral', count: sentimentCounts.neutral },
        ].map((tab) => (
          <button
            key={tab.value}
            onClick={() => setFilter(tab.value)}
            className={`px-4 py-2 rounded-lg whitespace-nowrap transition-colors ${
              filter === tab.value
                ? 'bg-blue-500 text-white'
                : 'bg-slate-800 text-slate-400 hover:text-white hover:bg-slate-700'
            }`}
          >
            {tab.label} ({tab.count})
          </button>
        ))}
      </div>

      {/* Error State */}
      {error && (
        <div className="bg-red-500/10 border border-red-500/30 rounded-xl p-6 text-center">
          <p className="text-red-400 mb-4">{error}</p>
          <button
            onClick={fetchNews}
            className="bg-red-500 hover:bg-red-600 text-white px-6 py-2 rounded-lg transition-colors"
          >
            Try Again
          </button>
        </div>
      )}

      {/* Loading State */}
      {loading && (
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          {[...Array(4)].map((_, i) => (
            <div key={i} className="bg-slate-800/50 rounded-xl p-6 animate-pulse">
              <div className="h-6 bg-slate-700 rounded w-3/4 mb-4"></div>
              <div className="h-4 bg-slate-700 rounded w-1/2 mb-4"></div>
              <div className="h-4 bg-slate-700 rounded w-full mb-2"></div>
              <div className="h-4 bg-slate-700 rounded w-full mb-2"></div>
              <div className="h-4 bg-slate-700 rounded w-2/3"></div>
            </div>
          ))}
        </div>
      )}

      {/* News Grid */}
      {!loading && !error && (
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          {filteredNews.map((item, index) => (
            <NewsCard key={index} news={item} />
          ))}
        </div>
      )}

      {!loading && !error && filteredNews.length === 0 && (
        <div className="text-center py-12">
          <p className="text-slate-400">No news articles found for this filter.</p>
        </div>
      )}
    </div>
  );
};

export default HomePage;
