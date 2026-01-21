# 🤖 Friday AI Assistant

A comprehensive voice-controlled AI assistant with multiple capabilities including web search, news retrieval, image generation, and PC automation.

## ✨ Features

### Core Capabilities
- 🎤 **Voice Control**: Natural language voice interaction with speech recognition and synthesis
- 💬 **Chat Interface**: Text-based conversation with context awareness
- 🔍 **Web Search**: Real-time web search with multiple search engines
- 📰 **News Integration**: Latest news from various categories
- 🖼️ **Image Generation**: AI-powered image creation and editing
- ⚙️ **PC Automation**: Control applications and system functions
- 🌐 **REST API**: Complete API for integration with other services

### Technical Features
- 🔐 **Secure Authentication**: JWT-based user authentication
- 📊 **Analytics**: Comprehensive usage analytics and monitoring
- 🗄️ **Database**: SQLite database with full CRUD operations
- 📝 **Logging**: Advanced logging system with rotation
- 🛡️ **Security**: Input validation, rate limiting, and threat protection
- 🎨 **Modern GUI**: Clean, responsive desktop interface

## 📁 Project Structure

```
Friday_ai_app/
├── 📁 src/                          # Source code
│   ├── 📁 core/                     # Core functionality
│   │   ├── 🤖 assistant.py          # Main AI assistant
│   │   ├── 🔊 voice_engine.py       # Voice synthesis & recognition
│   │   ├── 🧠 nlp_processor.py      # Natural language processing
│   │   └── ⚙️ config_manager.py     # Configuration management
│   │
│   ├── 📁 services/                 # Various services
│   │   ├── 📰 news_service.py       # News API service
│   │   ├── 🖼️ image_service.py      # Image generation
│   │   ├── 🔍 search_service.py     # Real-time search
│   │   └── 🤖 automation_service.py # PC automation
│   │
│   ├── 📁 api/                      # API endpoints
│   │   ├── 🌐 routes.py             # REST API routes
│   │   └── 🔐 auth.py               # Authentication
│   │
│   ├── 📁 utils/                    # Utility functions
│   │   ├── 📝 logger.py             # Logging system
│   │   ├── 🔒 security.py           # Security functions
│   │   └── 📊 analytics.py          # Analytics
│   │
│   └── 📁 models/                   # Data models
│       ├── 🗄️ database.py           # Database models
│       └── 📋 schemas.py            # Data schemas
│
├── 📁 frontend/                     # Frontend interface
│   ├── 🖼️ gui/                     # GUI components
│   ├── 🎨 assets/                  # Static files
│   └── 📱 web/                     # Web interface
│
├── 📁 tests/                        # Test files
├── 📁 docs/                         # Documentation
├── 📁 logs/                         # Log files
├── 📁 data/                         # Data storage
├── 🐍 requirements.txt              # Python dependencies
├── 📄 README.md                     # Project documentation
├── 🔧 .env                           # Environment variables
└── 🚀 main.py                       # Main entry point
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Git

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd Friday_ai_app
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your API keys
   ```

### Running the Application

#### Option 1: GUI Mode (Default)
```bash
python main.py
```

#### Option 2: Command Line Interface
```bash
python main.py --cli
```

#### Option 3: Voice Interface
```bash
python main.py --voice
```

#### Option 4: API Server Only
```bash
python main.py --api --port 8000
```

#### Option 5: Debug Mode
```bash
python main.py --debug
```

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the root directory:

```env
# OpenAI API (for image generation and advanced NLP)
OPENAI_API_KEY=your_openai_api_key_here

# News API
NEWS_API_KEY=your_news_api_key_here

# Image Generation API
IMAGE_API_KEY=your_image_api_key_here

# Security
SECRET_KEY=your_secret_key_here

# Database
DATABASE_URL=sqlite:///friday_ai.db

# Logging
LOG_LEVEL=INFO
```

### Configuration File

The application uses `config.json` for settings:

```json
{
  "app": {
    "name": "Friday AI Assistant",
    "version": "1.0.0",
    "debug": false
  },
  "ai": {
    "model": "gpt-3.5-turbo",
    "max_tokens": 1000,
    "temperature": 0.7
  },
  "voice": {
    "engine": "google_tts",
    "language": "en-US",
    "rate": 1.0
  }
}
```

## 🌐 API Documentation

Once the API server is running, visit:
- **API Documentation**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

### Authentication

All API endpoints (except `/auth/login`) require authentication:

```bash
# Login
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "admin123"}'

# Use the token for authenticated requests
curl -X POST "http://localhost:8000/assistant/text-input" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"text": "Hello, Friday!"}'
```

## 🎯 Usage Examples

### Voice Commands
- "Hey Friday, what's the weather like?"
- "Search for Python tutorials"
- "Generate an image of a sunset"
- "Open notepad"
- "Tell me the latest news"

### CLI Commands
```bash
# Interactive mode
python main.py --cli

# Available commands in CLI:
help     - Show available commands
status   - Show assistant status
clear    - Clear screen
quit     - Exit assistant
```

### API Usage
```python
import requests

# Login
response = requests.post("http://localhost:8000/auth/login", 
                        json={"username": "admin", "password": "admin123"})
token = response.json()["data"]["access_token"]

# Send message
headers = {"Authorization": f"Bearer {token}"}
response = requests.post("http://localhost:8000/assistant/text-input",
                        headers=headers,
                        json={"text": "Hello, Friday!"})
print(response.json()["data"]["response"])
```

## 🔒 Security Features

- **Input Validation**: Comprehensive validation against SQL injection, XSS, and command injection
- **Rate Limiting**: Configurable rate limiting for API endpoints
- **Authentication**: JWT-based authentication with secure token handling
- **Encryption**: Sensitive data encryption at rest
- **Audit Logging**: Complete audit trail of all actions

## 📊 Analytics and Monitoring

The application includes comprehensive analytics:

- **User Interactions**: Track all user queries and responses
- **Feature Usage**: Monitor which features are used most
- **Performance Metrics**: Track response times and system performance
- **Error Tracking**: Comprehensive error logging and reporting

## 🧪 Testing

Run the test suite:

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src

# Run specific test file
pytest tests/test_assistant.py
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 Development

### Code Style

The project uses:
- **Black** for code formatting
- **Flake8** for linting
- **MyPy** for type checking

```bash
# Format code
black src/

# Lint code
flake8 src/

# Type check
mypy src/
```

### Adding New Features

1. Create service in `src/services/`
2. Add API endpoints in `src/api/routes.py`
3. Update schemas in `src/models/schemas.py`
4. Add tests in `tests/`
5. Update documentation

## 🐛 Troubleshooting

### Common Issues

1. **Voice Recognition Not Working**
   - Install PyAudio: `pip install pyaudio`
   - Check microphone permissions
   - Ensure speech recognition library is installed

2. **API Server Not Starting**
   - Check if port is in use
   - Verify all dependencies are installed
   - Check logs for error messages

3. **GUI Not Starting**
   - Install tkinter (usually comes with Python)
   - Install requests: `pip install requests`
   - Check system compatibility

4. **Database Issues**
   - Ensure `data/` directory exists
   - Check file permissions
   - Recreate database: Delete `data/friday_ai.db`

### Logs

Check application logs in `logs/` directory:
- `friday.log` - Main application log
- `gui.log` - GUI-specific logs
- `api.log` - API server logs
- `errors.log` - Error logs only

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- OpenAI for GPT models and DALL-E
- Google for speech recognition and synthesis
- News API for news integration
- FastAPI for the web framework
- The open-source community for various libraries

## 📞 Support

For support and questions:
- Create an issue on GitHub
- Check the documentation
- Review the troubleshooting section

---

**Friday AI Assistant** - Your intelligent companion for productivity and automation! 🚀
