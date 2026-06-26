import React from 'react';
import './VoiceButton.css';
export default function VoiceButton({ isRecording, onStart, onStop, disabled }) {
  return (
    <button className={`voice-btn ${isRecording ? 'recording' : ''}`} onClick={isRecording ? onStop : onStart} disabled={disabled}>
      {isRecording ? '⏹' : '🎤'}<span>{isRecording ? 'Stop' : 'Speak'}</span>
    </button>
  );
}
