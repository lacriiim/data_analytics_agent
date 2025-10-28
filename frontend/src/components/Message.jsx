import React from 'react';

function Message({ message }) {
    const { query, result, type } = message;

    return (
        <div className={`message ${type}`}>
            {type === 'user' && <p><strong>You:</strong> {query}</p>}
            {type === 'agent' && <p><strong>Agent:</strong> {result}</p>}
            {type === 'past' && (
                <div>
                    <p><strong>You:</strong> {query}</p>
                    <p><strong>Agent:</strong> {result}</p>
                </div>
            )}
        </div>
    );
}

export default Message;
