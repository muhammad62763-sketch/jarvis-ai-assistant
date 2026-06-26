import React from 'react';
import './StatusBar.css';
const STATUS_MAP = {
  connecting: { color: '#ffaa00', label: 'Connecting...' },
  ready:      { color: '#00ff88', label: 'Online' },
  error:      { color: '#ff4455', label: 'Error' },
  disconnected: { color: '#888', label: 'Disconnected' },
};
export default function StatusBar({ status }) {
  const s = STATUS_MAP[status] || STATUS_MAP.disconnected;
  return (
    <div className="status-bar">
      <span className="dot" style={{ background: s.color, boxShadow: `0 0 8px ${s.color}` }} />
      <span>{s.label}</span>
    </div>
  );
}
