import React from 'react';
import SentimentBadge from './SentimentBadge';
import { TrendingUp, TrendingDown, Minus, ExternalLink } from 'lucide-react';

const NewsCard = ({ news }) => {
  const getImpactIcon = (impact) => {
    if (!impact) return <Minus className="w-4 h-4 text-gray-500" />;
    if (impact.toLowerCase().includes('positive')) return <TrendingUp className="w-4 h-4 text-green-500" />;
    if (impact.toLowerCase().includes('negative')) return <TrendingDown className="w-4 h-4 text-red-500" />;
    return <Minus className="w-4 h-4 text-gray-500" />;
  };

  const formatDate = (dateString) => {
    const date = new Date(dateString);
    return date.toLocaleDateString('en-US', { 
      month: 'short', 
      day: 'numeric', 
      hour: '2-digit', 
      minute: '2-digit' 
    });
  };

  return (
    <div className="bg-slate-800/50 backdrop-blur-sm border border-slate-700 rounded-xl p-6 hover:border-slate-600 transition-all duration-300">
      <div className="flex items-start justify-between mb-4">
        <div className="flex-1">
          <h3 className="text-lg font-semibold text-white mb-2 line-clamp-2">{news.title}</h3>
          <div className="flex items-center gap-3 text-sm text-slate-400">
            <span>{news.source}</span>
            <span>•</span>
            <span>{formatDate(news.published_at)}</span>
          </div>
        </div>
        <SentimentBadge sentiment={news.sentiment} />
      </div>

      <p className="text-slate-300 mb-4 line-clamp-3">{news.summary}</p>

      {news.ai_analysis && (
        <div className="bg-slate-900/50 rounded-lg p-4 mb-4">
          <h4 className="text-sm font-semibold text-blue-400 mb-3">AI Market Impact Analysis</h4>
          <div className="space-y-2 text-sm">
            <div className="flex items-start gap-2">
              {getImpactIcon(news.eur_usd_impact)}
              <div>
                <span className="text-slate-400 font-medium">EUR/USD:</span>
                <span className="text-slate-300 ml-2">{news.eur_usd_impact}</span>
              </div>
            </div>
            <div className="flex items-start gap-2">
              {getImpactIcon(news.gbp_usd_impact)}
              <div>
                <span className="text-slate-400 font-medium">GBP/USD:</span>
                <span className="text-slate-300 ml-2">{news.gbp_usd_impact}</span>
              </div>
            </div>
            <div className="flex items-start gap-2">
              {getImpactIcon(news.gold_impact)}
              <div>
                <span className="text-slate-400 font-medium">Gold:</span>
                <span className="text-slate-300 ml-2">{news.gold_impact}</span>
              </div>
            </div>
          </div>
        </div>
      )}

      <a
        href={news.url}
        target="_blank"
        rel="noopener noreferrer"
        className="inline-flex items-center gap-2 text-blue-400 hover:text-blue-300 text-sm transition-colors"
      >
        Read full article <ExternalLink className="w-4 h-4" />
      </a>
    </div>
  );
};

export default NewsCard;
