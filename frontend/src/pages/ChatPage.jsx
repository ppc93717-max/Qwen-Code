import React from 'react';
import ChatInterface from '../components/ChatInterface';

const ChatPage = () => {
  return (
    <div className="h-[calc(100vh-8rem)]">
      <div className="mb-6">
        <h1 className="text-3xl font-bold text-white mb-2">AI Financial Assistant</h1>
        <p className="text-slate-400">Chat with our AI-powered financial analyst for market insights and trading ideas</p>
      </div>
      <ChatInterface />
    </div>
  );
};

export default ChatPage;
