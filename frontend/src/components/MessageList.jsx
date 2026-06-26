import React, { useEffect, useRef } from 'react';
import './MessageList.css';
export default function MessageList({ messages }) {
  const endRef = useRef(null);
  useEffect(() => { endRef.current?.scrollIntoView({ behavior: 'smooth' }); }, [messages]);
  return (
    <div className="message-list">
      {messages.map((msg, i) => (
        <div key={i} className={`message ${msg.role}`}>
          <div className="bubble">
            <span className="role-label">{msg.role === 'user' ? '👤 You' : '⚡ JARVIS'}</span>
            <p>{msg.text}{msg.streaming && <span className="cursor">▌</span>}</p>
          </div>
        </div>
      ))}
      <div ref={endRef} />
    </div>
  );
}
