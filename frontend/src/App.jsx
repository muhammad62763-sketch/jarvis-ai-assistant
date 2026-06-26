import React, { useState, useEffect, useRef, useCallback } from 'react';
import './App.css';
import MessageList from './components/MessageList';
import VoiceButton from './components/VoiceButton';
import TextInput from './components/TextInput';
import StatusBar from './components/StatusBar';
import ToolLog from './components/ToolLog';

const WS_URL = 'ws://localhost:8000/api/v1/ws/voice';

export default function App() {
  const [messages, setMessages] = useState([]);
  const [status, setStatus] = useState('connecting');
  const [isRecording, setIsRecording] = useState(false);
  const [toolLogs, setToolLogs] = useState([]);
  const [partial, setPartial] = useState('');
  const wsRef = useRef(null);
  const mediaRef = useRef(null);

  const speak = useCallback((text) => {
    if (!text.trim()) return;
    window.speechSynthesis.cancel();
    const utt = new SpeechSynthesisUtterance(text);
    const voices = window.speechSynthesis.getVoices();
    const female = voices.find(v => /female|woman|zira|hazel|susan|victoria|samantha/i.test(v.name));
    if (female) utt.voice = female;
    utt.rate = 1.1;
    window.speechSynthesis.speak(utt);
  }, []);

  const connect = useCallback(() => {
    const ws = new WebSocket(WS_URL);
    ws.binaryType = 'arraybuffer';
    ws.onopen = () => setStatus('ready');
    ws.onclose = () => { setStatus('disconnected'); setTimeout(connect, 2000); };
    ws.onerror = () => setStatus('error');
    ws.onmessage = (e) => {
      const msg = JSON.parse(e.data);
      if (msg.type === 'ready') setStatus('ready');
      else if (msg.type === 'partial') setPartial(msg.text);
      else if (msg.type === 'user_text') {
        setPartial('');
        setMessages(prev => [...prev, { role: 'user', text: msg.text }]);
      } else if (msg.type === 'token') {
        setMessages(prev => {
          const last = prev[prev.length - 1];
          if (last && last.role === 'assistant' && last.streaming)
            return [...prev.slice(0, -1), { ...last, text: last.text + msg.text }];
          return [...prev, { role: 'assistant', text: msg.text, streaming: true }];
        });
      } else if (msg.type === 'response_done') {
        setMessages(prev => prev.map((m, i) => i === prev.length - 1 ? { ...m, streaming: false } : m));
        speak(msg.text);
      } else if (msg.type === 'tool_start') {
        setToolLogs(prev => [...prev, { tool: msg.tool, status: 'running', time: new Date().toLocaleTimeString() }]);
      } else if (msg.type === 'tool_result') {
        setToolLogs(prev => prev.map(t => t.tool === msg.tool && t.status === 'running'
          ? { ...t, status: 'done', result: JSON.stringify(msg.result).slice(0, 100) } : t));
      }
    };
    wsRef.current = ws;
  }, [speak]);

  useEffect(() => { connect(); }, [connect]);

  const startRecording = useCallback(async () => {
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: { sampleRate: 16000, channelCount: 1 } });
      const ctx = new AudioContext({ sampleRate: 16000 });
      const source = ctx.createMediaStreamSource(stream);
      const processor = ctx.createScriptProcessor(4096, 1, 1);
      processor.onaudioprocess = (e) => {
        const input = e.inputBuffer.getChannelData(0);
        const pcm = new Int16Array(input.length);
        for (let i = 0; i < input.length; i++)
          pcm[i] = Math.max(-32768, Math.min(32767, input[i] * 32768));
        if (wsRef.current?.readyState === WebSocket.OPEN)
          wsRef.current.send(pcm.buffer);
      };
      source.connect(processor);
      processor.connect(ctx.destination);
      mediaRef.current = { stream, ctx, processor, source };
      setIsRecording(true);
    } catch (err) { console.error('Mic error:', err); }
  }, []);

  const stopRecording = useCallback(() => {
    if (mediaRef.current) {
      const { stream, ctx, processor, source } = mediaRef.current;
      source.disconnect(); processor.disconnect();
      stream.getTracks().forEach(t => t.stop());
      ctx.close(); mediaRef.current = null;
    }
    setIsRecording(false);
  }, []);

  const sendText = useCallback((text) => {
    if (wsRef.current?.readyState === WebSocket.OPEN)
      wsRef.current.send(JSON.stringify({ type: 'text_input', text }));
  }, []);

  return (
    <div className="app">
      <div className="header">
        <div className="logo">⚡ JARVIS</div>
        <StatusBar status={status} />
      </div>
      <div className="main">
        <div className="chat-panel">
          {partial && <div className="partial-text">🎤 {partial}</div>}
          <MessageList messages={messages} />
        </div>
        <div className="side-panel"><ToolLog logs={toolLogs} /></div>
      </div>
      <div className="footer">
        <TextInput onSend={sendText} disabled={status !== 'ready'} />
        <VoiceButton isRecording={isRecording} onStart={startRecording} onStop={stopRecording} disabled={status !== 'ready'} />
      </div>
    </div>
  );
}
