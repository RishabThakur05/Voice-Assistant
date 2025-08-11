import React, { useState, useRef } from 'react';

const VoiceAssistant = () => {
  const [listening, setListening] = useState(false);
  const [transcript, setTranscript] = useState('');
  const [response, setResponse] = useState('');
  const recognitionRef = useRef(null);

  const startRecognition = () => {
    let SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
    if (!SpeechRecognition) {
      setResponse('Speech recognition not supported in this browser.');
      return;
    }
    const recognition = new SpeechRecognition();
    recognition.lang = 'en-US';
    recognition.continuous = false;
    recognition.interimResults = false;
    recognition.onstart = () => setListening(true);
    recognition.onend = () => setListening(false);
    recognition.onerror = (event) => {
      setListening(false);
      setResponse('Error: ' + event.error);
    };
    recognition.onresult = (event) => {
      const text = event.results[0][0].transcript;
      setTranscript(text);
      sendCommand(text);
    };
    recognitionRef.current = recognition;
    recognition.start();
  };

  const stopRecognition = () => {
    if (recognitionRef.current) {
      recognitionRef.current.stop();
    }
  };

  const sendCommand = async (command) => {
    setResponse('Processing...');
    try {
      const res = await fetch('http://localhost:8000/command', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ command })
      });
      const data = await res.json();
      setResponse(data.status || JSON.stringify(data));
      speakText(data.status || 'Task started.');
    } catch (err) {
      setResponse('Error: ' + err.message);
    }
  };

  const speakText = (text) => {
    if ('speechSynthesis' in window) {
      const utter = new window.SpeechSynthesisUtterance(text);
      window.speechSynthesis.speak(utter);
    }
  };

  return (
    <div style={{ textAlign: 'center', marginTop: 50 }}>
      <h1>Voice Assistant</h1>
      <button
        onClick={listening ? stopRecognition : startRecognition}
        style={{ fontSize: '1.5em', padding: '10px 30px', borderRadius: 10, border: 'none', background: listening ? '#f44336' : '#4CAF50', color: 'white', cursor: 'pointer' }}
      >
        {listening ? '🛑 Stop' : '🎤 Speak'}
      </button>
      <div style={{ marginTop: 20, fontSize: '1.2em' }}>
        {transcript && <div><b>You said:</b> {transcript}</div>}
        {response && <div><b>Assistant:</b> {response}</div>}
      </div>
    </div>
  );
};

export default VoiceAssistant; 