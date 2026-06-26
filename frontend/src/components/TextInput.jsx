import React, { useState } from 'react';
import './TextInput.css';
export default function TextInput({ onSend, disabled }) {
  const [text, setText] = useState('');
  const send = () => { if (!text.trim() || disabled) return; onSend(text.trim()); setText(''); };
  return (
    <div className="text-input-wrap">
      <input className="text-input" value={text} onChange={e => setText(e.target.value)}
        onKeyDown={e => e.key === 'Enter' && send()} placeholder="Type a message..." disabled={disabled} />
      <button className="send-btn" onClick={send} disabled={disabled || !text.trim()}>Send</button>
    </div>
  );
}
