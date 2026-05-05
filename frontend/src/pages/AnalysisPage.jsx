import React, { useState, useEffect } from 'react';
import MarketAnalysisPage from '../components/MarketAnalysisPage';

const AnalysisPage = () => {
  const [analysis, setAnalysis] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  const fetchAnalysis = async () => {
    try {
      setLoading(true);
      const response = await fetch('http://localhost:8000/api/market-analysis');
      if (!response.ok) throw new Error('Failed to fetch analysis');
      const data = await response.json();
      setAnalysis(data);
      setError(null);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchAnalysis();
  }, []);

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold text-white mb-2">Market Analysis</h1>
          <p className="text-slate-400">Comprehensive AI-powered analysis of major financial markets</p>
        </div>
        <button
          onClick={fetchAnalysis}
          disabled={loading}
          className="bg-blue-500 hover:bg-blue-600 disabled:bg-slate-700 text-white px-6 py-3 rounded-xl transition-colors"
        >
          Refresh Analysis
        </button>
      </div>

      {error && (
        <div className="bg-red-500/10 border border-red-500/30 rounded-xl p-6 text-center">
          <p className="text-red-400">{error}</p>
        </div>
      )}

      {loading && (
        <div className="space-y-6">
          <div className="h-32 bg-slate-800/50 rounded-xl animate-pulse"></div>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            {[...Array(3)].map((_, i) => (
              <div key={i} className="h-48 bg-slate-800/50 rounded-xl animate-pulse"></div>
            ))}
          </div>
        </div>
      )}

      {!loading && !error && analysis && (
        <MarketAnalysisPage analysis={analysis} />
      )}
    </div>
  );
};

export default AnalysisPage;
