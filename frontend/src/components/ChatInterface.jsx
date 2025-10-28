import React, { useState, useEffect } from 'react';
import { analyzeDataset, getAnalyses } from '../services/api';
import Message from './Message';

function ChatInterface({ dataset }) {
    const [query, setQuery] = useState('');
    const [messages, setMessages] = useState([]);

    useEffect(() => {
        const fetchAnalyses = async () => {
            if (dataset) {
                try {
                    const response = await getAnalyses(dataset.id);
                    setMessages(response.data.map(analysis => ({...analysis, type: 'past'})));
                } catch (error) {
                    console.error('Error fetching analyses', error);
                }
            }
        };

        fetchAnalyses();
    }, [dataset]);

    const handleSubmit = async (e) => {
        e.preventDefault();
        if (!query) return;

        const userMessage = { query, type: 'user' };
        setMessages([...messages, userMessage]);

        try {
            const response = await analyzeDataset(dataset.id, query);
            const agentMessage = { result: response.data.result, type: 'agent' };
            setMessages([...messages, userMessage, agentMessage]);
        } catch (error) {
            console.error('Error analyzing dataset', error);
            const errorMessage = { result: 'Error analyzing dataset', type: 'agent' };
            setMessages([...messages, userMessage, errorMessage]);
        }
        setQuery('');
    };

    return (
        <div>
            <h2>Chat with {dataset.filename}</h2>
            <div className="chat-history">
                {messages.map((msg, index) => (
                    <Message key={index} message={msg} />
                ))}
            </div>
            <form onSubmit={handleSubmit}>
                <input
                    type="text"
                    value={query}
                    onChange={(e) => setQuery(e.target.value)}
                    placeholder="Ask a question about the data..."
                />
                <button type="submit">Send</button>
            </form>
        </div>
    );
}

export default ChatInterface;
