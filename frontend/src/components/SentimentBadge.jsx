import React from 'react';

const SentimentBadge = ({ sentiment }) => {
  const colors = {
    bullish: 'bg-green-500/20 text-green-400 border-green-500/30',
    bearish: 'bg-red-500/20 text-red-400 border-red-500/30',
    neutral: 'bg-gray-500/20 text-gray-400 border-gray-500/30',
  };

  const icons = {
    bullish: '↑',
    bearish: '↓',
    neutral: '→',
  };

  return (
    <span className={`px-3 py-1 rounded-full text-xs font-semibold border ${colors[sentiment] || colors.neutral}`}>
      {icons[sentiment]} {sentiment.toUpperCase()}
    </span>
  );
};

export default SentimentBadge;
