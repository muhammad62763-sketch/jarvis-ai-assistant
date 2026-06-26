import React from 'react';
import './ToolLog.css';
export default function ToolLog({ logs }) {
  return (
    <div className="tool-log">
      <div className="tool-log-title">🔧 Tool Activity</div>
      {logs.length === 0 && <div className="no-logs">No tools used yet</div>}
      {[...logs].reverse().map((log, i) => (
        <div key={i} className={`log-entry ${log.status}`}>
          <div className="log-tool">{log.tool}</div>
          <div className="log-meta"><span>{log.time}</span><span>{log.status === 'running' ? '⏳' : '✅'}</span></div>
          {log.result && <div className="log-result">{log.result}</div>}
        </div>
      ))}
    </div>
  );
}
