# 🎤 VoiceWeave

Transform research topics into engaging audio scripts with AI-powered content creation.

## ✨ Features

- 🔍 **Intelligent Research** - Automatically search and gather relevant information
- 📄 **Content Extraction** - Extract key insights from multiple sources
- 📝 **Smart Script Generation** - Create engaging, coherent scripts from research
- 🎧 **Text-to-Speech** - Convert scripts to natural-sounding audio
- 🖥️ **Interactive Web UI** - User-friendly Streamlit interface
- 🔌 **REST API** - Flask backend for programmatic access
- 📊 **Real-time Progress** - Track pipeline execution step-by-step

## 📋 Prerequisites

- Python 3.10+
- Conda environment manager (optional but recommended)
- API Keys for:
  - [Google Gemini](https://makersuite.google.com/)
  - [Deepgram](https://console.deepgram.com/)
  - [Firecrawl](https://www.firecrawl.dev/)
  - [SerpAPI](https://serpapi.com/)

## 🚀 Quick Start

### 1. Activate Virtual Environment

**Using Conda:**
```bash
conda activate aiagents
```

**Using venv:**
```bash
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file in the project root:

```env
SERP_API_KEY=your_serp_api_key
FIRECRAWL_API_KEY=your_firecrawl_api_key
DEEPGRAM_API_KEY=your_deepgram_api_key
GEMINI_API_KEY=your_gemini_api_key
```

### 4. Run VoiceWeave

**Web Interface (Recommended):**
```bash
streamlit run streamlit_app.py
```
Opens at `http://localhost:8501`

**Command Line:**
```bash
python main.py
```

**REST API Server:**
```bash
python app.py
```
Runs at `http://localhost:5000`

## 📁 Project Structure

```
projectai/
├── README.md                  # This file
├── requirements.txt           # Python dependencies
├── .env                       # Environment variables (not in git)
├── config.py                  # Configuration settings
├── main.py                    # CLI entry point
├── app.py                     # Flask API server
├── streamlit_app.py           # Web UI (Streamlit)
├── agents/                    # Core AI agents
│   ├── __init__.py
│   ├── research_agent.py      # Web research
│   ├── content_agent.py       # Content extraction
│   ├── script_agent.py        # Script generation
│   └── tts_agent.py           # Text-to-speech
├── audio/                     # Generated audio files
├── venv/                      # Virtual environment (local)
└── genai_env/                 # Virtual environment (local)
```

## 🔧 How It Works

### Pipeline Flow

```
User Query
    ↓
[Research Agent] → Gathers relevant links via SerpAPI
    ↓
[Content Agent] → Extracts content from links via Firecrawl
    ↓
[Script Agent] → Generates script via Google Gemini
    ↓
[TTS Agent] → Converts to audio via Deepgram
    ↓
Audio File Output
```

### Core Components

**Research Agent** (`research_agent.py`)
- Searches the web for relevant information
- Returns ranked links by relevance

**Content Agent** (`content_agent.py`)
- Scrapes and extracts content from URLs
- Cleans and processes text

**Script Agent** (`script_agent.py`)
- Generates engaging scripts from content
- Uses Google Gemini for intelligent composition

**TTS Agent** (`tts_agent.py`)
- Converts text to natural-sounding speech
- Uses Deepgram API for high-quality audio

## 💻 API Endpoints

**Base URL:** `http://localhost:5000`

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/run-pipeline` | POST | Run complete pipeline |
| `/api/research` | POST | Research only |
| `/api/content` | POST | Content extraction only |
| `/api/script` | POST | Script generation only |
| `/api/tts` | POST | Text-to-speech only |
| `/api/health` | GET | Health check |

**Example Request:**
```bash
curl -X POST http://localhost:5000/api/run-pipeline \
  -H "Content-Type: application/json" \
  -d '{"query": "How does machine learning work?"}'
```

## 📝 Usage Examples

### Web Interface

1. Open `http://localhost:8501`
2. Enter a topic or question in the input field
3. Click "🚀 Run Pipeline"
4. Watch real-time progress updates
5. Download generated script and audio

### Command Line

```bash
python main.py
```

Then follow the prompts:
```
🤖 VoiceWeave Started
Enter your query: How does photosynthesis work?
🔗 Found 10 links
📄 Extracted content
📝 Script generated
🎧 Audio generated: audio/output_*.wav
```

### Python Script

```python
from agents.research_agent import ResearchAgent
from agents.content_agent import ContentAgent
from agents.script_agent import ScriptAgent
from agents.tts_agent import TTSAgent

query = "What is quantum computing?"

research = ResearchAgent().run(query)
content = ContentAgent().run(research)
script = ScriptAgent().run(content, query)
audio = TTSAgent().run(script)

print(f"Audio saved: {audio}")
```

## ⚙️ Configuration

### Config File (`config.py`)

Modify `config.py` to adjust:
- Model parameters
- API timeouts
- Content extraction settings
- Voice parameters

### Environment Variables

All API keys should be in `.env`:

```env
# Required
SERP_API_KEY=xxx
FIRECRAWL_API_KEY=xxx
DEEPGRAM_API_KEY=xxx
GEMINI_API_KEY=xxx

# Optional
FLASK_ENV=development
DEBUG=True
```

## 🐛 Troubleshooting

**Missing API Keys**
```
Error: Missing environment variables
```
→ Add all required keys to `.env` file

**Port Already in Use**
```bash
# Change port for Streamlit
streamlit run streamlit_app.py --server.port 8502

# Change port for Flask
python app.py --port 5001
```

**Virtual Environment Issues**
```bash
# Reinstall dependencies
pip install --upgrade -r requirements.txt

# Restart VS Code and terminal
```

**Audio Quality Issues**
- Check Deepgram API limits
- Ensure DEEPGRAM_API_KEY is valid
- Try different voice settings in `config.py`

## 📦 Dependencies

Key packages:
- `streamlit` - Web UI framework
- `flask` - REST API backend
- `google-generativeai` - Script generation
- `deepgram-sdk` - Text-to-speech
- `requests` - HTTP client
- `python-dotenv` - Environment management

See `requirements.txt` for full list.

## 🔐 Security

- Never commit `.env` file
- Keep API keys confidential
- Use environment variables for secrets
- Validate user input before processing
- Use HTTPS in production

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push and open a pull request

## 💡 Future Enhancements

- Multiple language support
- Custom voice selection
- Video generation
- Real-time streaming
- Multi-agent collaboration
- Advanced caching system
- Database integration

## 📧 Support

For issues or questions:
- Create a GitHub issue
- Check existing documentation
- Review error messages carefully

---

**Made with ❤️ by Your Team**

Happy Voice Weaving! 🎤✨
