# AI Agent Pipeline - Complete Setup Guide

Welcome! This project combines a Python backend (API server) with a modern React frontend.

## 🚀 Quick Start

### Step 1: Install Python Dependencies

```bash
# In the project root directory
pip install -r requirements.txt
```

### Step 2: Start the Flask Backend

```bash
# In the project root directory
python app.py
```

The API server will start on `http://localhost:5000`

You should see output like:
```
 * Running on http://127.0.0.1:5000
```

### Step 3: Install Node Dependencies (in another terminal)

```bash
cd frontend
npm install
```

### Step 4: Start the React Frontend

```bash
cd frontend
npm start
```

The frontend will open at `http://localhost:3000`

## 📁 Project Structure

```
projectai/
├── main.py                    # CLI version of the pipeline
├── app.py                     # Flask API server
├── config.py                  # Configuration and API keys
├── requirements.txt           # Python dependencies
├── .env                       # Environment variables (API keys)
├── agents/                    # Python agents
│   ├── research_agent.py
│   ├── content_agent.py
│   ├── script_agent.py
│   └── tts_agent.py
└── frontend/                  # React application
    ├── package.json
    ├── public/
    │   └── index.html
    └── src/
        ├── components/        # React components
        ├── services/         # API communication
        ├── styles/           # CSS styling
        ├── App.js
        └── index.js
```

## 🔧 Architecture

### Backend (Flask)
- **Purpose**: Serves API endpoints for the React frontend
- **Port**: 5000
- **Endpoints**:
  - `POST /api/run-pipeline` - Run complete pipeline
  - `POST /api/research` - Research agent only
  - `POST /api/content` - Content extraction only
  - `POST /api/script` - Script generation only
  - `POST /api/tts` - Text-to-speech only
  - `GET /api/health` - Health check

### Frontend (React)
- **Purpose**: Interactive user interface
- **Port**: 3000
- **Features**:
  - Query input
  - Real-time progress tracking
  - Results display (Script, Audio, Sources)
  - Copy and download functionality

## 🔑 Configuration

### Environment Variables (.env file)

```
SERP_API_KEY=your_serp_key
FIRECRAWL_API_KEY=your_firecrawl_key
DEEPGRAM_API_KEY=your_deepgram_key
GEMINI_API_KEY=your_gemini_key
```

All keys are required for the pipeline to work.

## 📊 Pipeline Flow

```
User Query
    ↓
Research Agent (🔍) → Searches web for sources
    ↓
Content Agent (📄) → Extracts and cleans content
    ↓
Script Agent (🧠) → Generates spoken script
    ↓
TTS Agent (🎧) → Converts script to audio
    ↓
Results (Script + Audio + Sources)
```

## 🐛 Troubleshooting

### Backend issues
```bash
# Check if port 5000 is available
lsof -i :5000

# Install missing Python package
pip install flask flask-cors
```

### Frontend issues
```bash
# Clear npm cache and reinstall
rm -rf frontend/node_modules frontend/package-lock.json
cd frontend && npm install
```

### API Connection Error
- Ensure backend is running on port 5000
- Check CORS is enabled in `app.py`
- Verify firewall settings

## 🎯 Usage

1. Open the React frontend at `http://localhost:3000`
2. Enter your query in the input field
3. Click "🚀 Run Pipeline"
4. Wait for processing
5. View results in tabs:
   - **Script**: Generated content script
   - **Audio**: Playable audio file
   - **Sources**: Research sources used

## 📦 Dependencies

### Python
- google-generativeai (Gemini API)
- deepgram-sdk (Text-to-speech)
- requests (HTTP requests)
- flask (Web server)
- flask-cors (API requests)
- python-dotenv (Environment variables)

### Node.js
- react (UI framework)
- axios (HTTP client)
- react-icons (Icon library)

## 🔄 Alternative: CLI Mode

You can also run the pipeline from command line:

```bash
python main.py
```

This will prompt for input and run the pipeline without the web interface.

## 📝 Notes

- Audio files are saved in the project root with timestamps
- API keys are required and must be valid
- Internet connection needed for web searches and API calls
- First run may take longer due to model initialization

## 🆘 Getting Help

1. Check the Flask console for backend errors
2. Check the browser console (F12) for frontend errors
3. Verify all API keys are correct and active
4. Ensure Python 3.8+ and Node.js 14+ are installed

## 🔐 Security Notes

- Never commit `.env` file with real API keys
- Keep API keys confidential
- Use environment variables in production
- CORS is enabled for localhost development only

---

**Happy querying! 🚀**
