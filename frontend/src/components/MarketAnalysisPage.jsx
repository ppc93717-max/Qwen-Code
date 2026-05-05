import React from 'react';
import { TrendingUp, TrendingDown, Activity, DollarSign, PoundSterling, Gold } from 'lucide-react';

const MarketAnalysisPage = ({ analysis }) => {
  if (!analysis) {
    return (
      <div className="flex items-center justify-center h-64">
        <div className="text-slate-400">Loading market analysis...</div>
      </div>
    );
  }

  const getSentimentColor = (sentiment) => {
    switch (sentiment.toLowerCase()) {
      case 'bullish': return 'text-green-400 bg-green-500/20 border-green-500/30';
      case 'bearish': return 'text-red-400 bg-red-500/20 border-red-500/30';
      default: return 'text-gray-400 bg-gray-500/20 border-gray-500/30';
    }
  };

  const MarketCard = ({ title, icon: Icon, content, color }) => (
    <div className="bg-slate-800/50 backdrop-blur-sm border border-slate-700 rounded-xl p-6 hover:border-slate-600 transition-all duration-300">
      <div className="flex items-center gap-3 mb-4">
        <div className={`w-12 h-12 rounded-xl ${color} flex items-center justify-center`}>
          <Icon className="w-6 h-6" />
        </div>
        <h3 className="text-xl font-semibold text-white">{title}</h3>
      </div>
      <p className="text-slate-300 leading-relaxed">{content}</p>
    </div>
  );

  return (
    <div className="space-y-6">
      {/* Overall Sentiment */}
      <div className="bg-gradient-to-r from-slate-800/80 to-slate-900/80 backdrop-blur-sm border border-slate-700 rounded-xl p-6">
        <div className="flex items-center justify-between">
          <div>
            <h2 className="text-2xl font-bold text-white mb-2">Market Sentiment Overview</h2>
            <p className="text-slate-400">Real-time analysis based on latest financial news</p>
          </div>
          <div className={`px-6 py-3 rounded-full text-lg font-bold border ${getSentimentColor(analysis.overall_sentiment)}`}>
            {analysis.overall_sentiment.toUpperCase()}
          </div>
        </div>
      </div>

      {/* Market Cards */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        <MarketCard
          title="EUR/USD"
          icon={DollarSign}
          content={analysis.eur_usd}
          color="bg-blue-500/20 text-blue-400"
        />
        <MarketCard
          title="GBP/USD"
          icon={PoundSterling}
          content={analysis.gbp_usd}
          color="bg-purple-500/20 text-purple-400"
        />
        <MarketCard
          title="Gold (XAU/USD)"
          icon={Activity}
          content={analysis.gold}
          color="bg-yellow-500/20 text-yellow-400"
        />
      </div>

      {/* Additional Insights */}
      <div className="bg-slate-800/50 backdrop-blur-sm border border-slate-700 rounded-xl p-6">
        <h3 className="text-xl font-semibold text-white mb-4">Key Factors to Watch</h3>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div className="flex items-start gap-3 p-4 bg-slate-900/50 rounded-lg">
            <TrendingUp className="w-5 h-5 text-green-400 mt-1" />
            <div>
              <h4 className="text-white font-medium mb-1">Central Bank Policies</h4>
              <p className="text-slate-400 text-sm">Monitor Fed, ECB, and BoE interest rate decisions and forward guidance.</p>
            </div>
          </div>
          <div className="flex items-start gap-3 p-4 bg-slate-900/50 rounded-lg">
            <TrendingDown className="w-5 h-5 text-red-400 mt-1" />
            <div>
              <h4 className="text-white font-medium mb-1">Economic Data</h4>
              <p className="text-slate-400 text-sm">Watch inflation reports, GDP growth, and employment data releases.</p>
            </div>
          </div>
          <div className="flex items-start gap-3 p-4 bg-slate-900/50 rounded-lg">
            <Activity className="w-5 h-5 text-yellow-400 mt-1" />
            <div>
              <h4 className="text-white font-medium mb-1">Geopolitical Events</h4>
              <p className="text-slate-400 text-sm">Stay informed about global political developments affecting market sentiment.</p>
            </div>
          </div>
          <div className="flex items-start gap-3 p-4 bg-slate-900/50 rounded-lg">
            <DollarSign className="w-5 h-5 text-blue-400 mt-1" />
            <div>
              <h4 className="text-white font-medium mb-1">Market Liquidity</h4>
              <p className="text-slate-400 text-sm">Track trading volumes and market depth for optimal entry/exit points.</p>
            </div>
          </div>
        </div>
      </div>

      {/* Timestamp */}
      <div className="text-center text-slate-500 text-sm">
        Last updated: {new Date(analysis.timestamp).toLocaleString()}
      </div>
    </div>
  );
};

export default MarketAnalysisPage;
