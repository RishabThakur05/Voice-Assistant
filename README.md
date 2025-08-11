# 🎤 Voice Assistant

A powerful and intelligent voice assistant built with Python and React that can perform various tasks through voice commands. This project combines speech recognition, text-to-speech, and a modern web interface to create an interactive voice-controlled assistant.

## ✨ Features

- **🎯 Voice Commands**: Natural language processing for intuitive interaction
- **⏰ Time & Date**: Get current time and date information
- **🚀 App Launcher**: Open applications on your system
- **🎵 Music Player**: Control music playback with voice commands
- **🔍 Web Search**: Search the internet using voice commands
- **📚 Wikipedia Search**: Get information from Wikipedia
- **💻 Modern Web Interface**: Beautiful React-based frontend with real-time speech recognition
- **🔊 Text-to-Speech**: Hear responses from the assistant
- **🌐 Cross-Platform**: Works on Windows, macOS, and Linux

## 🏗️ Project Structure

```
Voice Assistant/
├── frontend/                 # React web application
│   ├── src/
│   │   ├── VoiceAssistant.jsx  # Main voice assistant component
│   │   ├── App.jsx             # Main app component
│   │   └── index.css           # Styling
│   ├── package.json            # Frontend dependencies
│   └── vite.config.js          # Vite configuration
├── tasks/                     # Voice command handlers
│   ├── app_launcher.py        # Application launcher
│   ├── music_player.py        # Music player controls
│   ├── time_task.py           # Time and date functions
│   ├── web_search.py          # Web search functionality
│   └── wiki_search.py         # Wikipedia search
├── main.py                    # Main Python application
├── server.py                  # FastAPI backend server
├── speech_engine.py           # Text-to-speech engine
├── recognizer.py              # Speech recognition
├── gui.py                     # Tkinter GUI (alternative interface)
└── requirements.txt            # Python dependencies
```

## 🚀 Installation

### Prerequisites

- Python 3.7 or higher
- Node.js 16 or higher
- Microphone and speakers
- Internet connection (for web search and Wikipedia features)

### Backend Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/voice-assistant.git
   cd voice-assistant
   ```

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Start the backend server**
   ```bash
   python server.py
   ```
   The server will run on `http://localhost:8000`

### Frontend Setup

1. **Navigate to the frontend directory**
   ```bash
   cd frontend
   ```

2. **Install Node.js dependencies**
   ```bash
   npm install
   ```

3. **Start the development server**
   ```bash
   npm run dev
   ```
   The frontend will run on `http://localhost:5173`

## 🎯 Usage

### Voice Commands

The assistant responds to the following voice commands:

- **"What time is it?"** - Get current time
- **"Open [application name]"** - Launch applications
- **"Play [song/artist]"** - Control music playback
- **"Search for [query]"** - Perform web searches
- **"Tell me about [topic]"** - Get Wikipedia information
- **"Exit" or "Quit"** - Close the assistant

### Using the Web Interface

1. Open your browser and go to `http://localhost:5173`
2. Click the "🎤 Speak" button to start voice recognition
3. Speak your command clearly
4. The assistant will process your request and respond
5. Click "🛑 Stop" to stop listening

### Using the Python Interface

1. Run the main application:
   ```bash
   python main.py
   ```
2. Speak commands when prompted
3. Say "exit" or "quit" to close

## 🛠️ Technologies Used

### Backend
- **Python 3.7+** - Core programming language
- **FastAPI** - Modern web framework for the API
- **SpeechRecognition** - Speech recognition library
- **pyttsx3** - Text-to-speech engine
- **Wikipedia** - Wikipedia API wrapper
- **pywhatkit** - Web automation and search

### Frontend
- **React 19** - Modern JavaScript framework
- **Vite** - Fast build tool and dev server
- **Web Speech API** - Browser-based speech recognition
- **CSS3** - Modern styling

## 🔧 Configuration

### Microphone Settings
- Ensure your microphone is properly connected and configured
- Check system audio settings for input/output devices
- Test microphone permissions in your browser

### API Keys (Optional)
Some features may require API keys for enhanced functionality:
- Web search APIs for better search results
- Music service APIs for enhanced music control

## 🐛 Troubleshooting

### Common Issues

1. **Speech Recognition Not Working**
   - Check microphone permissions
   - Ensure microphone is not muted
   - Try refreshing the browser

2. **Text-to-Speech Issues**
   - Verify system audio is working
   - Check if speech synthesis is supported in your browser

3. **Python Dependencies**
   - Update pip: `pip install --upgrade pip`
   - Install dependencies in a virtual environment

### Browser Compatibility

- **Chrome/Edge**: Full support for all features
- **Firefox**: Limited speech recognition support
- **Safari**: Basic functionality

## 🤝 Contributing

We welcome contributions! Here's how you can help:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Guidelines

- Follow PEP 8 for Python code
- Use ESLint for JavaScript/React code
- Write clear commit messages
- Add tests for new features
- Update documentation as needed

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Speech recognition powered by Google's Web Speech API
- Text-to-speech functionality using pyttsx3
- Wikipedia API for information retrieval
- React community for the excellent framework

## 📞 Support

If you encounter any issues or have questions:

- Create an issue on GitHub
- Check the troubleshooting section above
- Review the project documentation

---

**Made with ❤️ by [Your Name]**

*Star this repository if you found it helpful!*
