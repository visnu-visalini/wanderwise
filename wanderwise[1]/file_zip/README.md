# 🌍 WanderWise+ - AI-Powered Location-Based Smart Travel Guide

WanderWise+ is an advanced AI-powered travel companion that helps you discover amazing places, plan optimized itineraries, and get personalized recommendations using Foursquare data and cutting-edge AI technology.

## ✨ Features

### Core Features
- 🗺️ **Interactive Map Visualization** with Folium integration
- 🤖 **AI-Powered Travel Assistant** supporting multiple LLM models
- 📍 **Foursquare API Integration** for real-time place data
- 🔍 **Semantic Search Engine** using SentenceTransformers and FAISS
- 📋 **Smart Itinerary Builder** with route optimization
- 👤 **User Authentication** and session management
- 💬 **Chat Interface** for natural language queries

### Advanced Features
- 🌐 **Multi-language Support** with auto-translation
- 🎙️ **Voice Input/Output** capabilities
- 📱 **Real-time Weather Integration**
- 🖼️ **Multimodal Search** (image-based landmark queries)
- 📄 **Export Options** (PDF, CSV, TXT)
- 🔄 **Offline Mode** with cached data
- 📊 **Confidence Scoring** for recommendations

## 🛠️ Tech Stack

- **Frontend**: Streamlit with custom CSS
- **Maps**: Folium + OpenStreetMap
- **AI/ML**: SentenceTransformers, FAISS, Ollama, OpenAI
- **APIs**: Foursquare Places API, OpenWeatherMap
- **Database**: SQLite with bcrypt authentication
- **Languages**: Python 3.10+

## 🚀 Quick Start

### Prerequisites

1. **Python 3.10+** installed
2. **Foursquare API Key** (required) - Get it from [Foursquare Developer](https://developer.foursquare.com/)
3. **OpenWeatherMap API Key** (optional) - Get it from [OpenWeatherMap](https://openweathermap.org/api)
4. **OpenAI API Key** (optional) - Get it from [OpenAI](https://platform.openai.com/)

### Installation

1. **Clone the repository**
```bash
git clone <repository-url>
cd wanderwise
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Set up environment variables**
```bash
cp .env.example .env
```

Edit `.env` file with your API keys:
```env
FOURSQUARE_API_KEY=your_foursquare_api_key_here
OPENWEATHER_API_KEY=your_openweather_api_key_here  # Optional
OPENAI_API_KEY=your_openai_api_key_here            # Optional
```

4. **Install Ollama (for local AI)**
```bash
# Install Ollama from https://ollama.ai/
# Then pull a model:
ollama pull llama3
```

5. **Run the application**
```bash
streamlit run app.py
```

6. **Open your browser** to `http://localhost:8501`

## 📖 Usage Guide

### Getting Started

1. **Register/Login** - Create an account or login
2. **Set Location** - Enter your current location or use GPS
3. **Create Session** - Start a new travel session
4. **Ask Questions** - Use the AI assistant to find places
5. **Build Itinerary** - Add places to your travel plan
6. **Optimize Route** - Let AI optimize your itinerary

### Example Queries

- "Find the best restaurants near me"
- "Show me historical attractions in this area"
- "I want to visit museums and art galleries"
- "Recommend family-friendly activities"
- "Where can I find good coffee shops?"

### Using the Map

- 🔍 **Click** on the map to set a new search location
- 📍 **Click markers** to see place details
- ➕ **Add to Itinerary** directly from map popups
- 🎛️ **Use controls** to filter and customize the view

### Managing Itineraries

- ➕ **Add places** from search results or map
- 🔄 **Reorder places** with drag & drop or buttons
- ⏱️ **Set visit times** and durations
- 🤖 **Get AI suggestions** for optimization
- 📤 **Export** your itinerary in multiple formats

## 🔧 Configuration

### AI Models

WanderWise+ supports multiple AI models:

- **Ollama** (Local, Free) - Default option
- **OpenAI GPT** (API, Paid) - Higher quality responses
- **GPT4All** (Local, Free) - Alternative local option

### Customization

Edit `config.py` to customize:
- Default search radius
- Supported languages
- Cache settings
- Model preferences

## 📁 Project Structure

```
wanderwise/
├── app.py                 # Main Streamlit application
├── config.py             # Configuration management
├── requirements.txt      # Python dependencies
├── .env.example          # Environment variables template
├── utils/                # Core utilities
│   ├── auth.py           # Authentication system
│   ├── session.py        # Session management
│   ├── foursquare_client.py  # Foursquare API client
│   ├── semantic_search.py    # Semantic search engine
│   └── llm_client.py     # LLM integration
├── components/           # UI components
│   ├── sidebar.py        # Sidebar with controls
│   ├── map_view.py       # Interactive map
│   ├── chat_interface.py # AI chat interface
│   └── itinerary.py      # Itinerary management
├── data/                 # Data storage
├── logs/                 # Application logs
└── tests/                # Test files
```

## 🔑 API Keys Setup

### Foursquare API (Required)

1. Go to [Foursquare Developer](https://developer.foursquare.com/)
2. Create an account and new app
3. Copy your API key to `.env` file

### OpenWeatherMap API (Optional)

1. Go to [OpenWeatherMap](https://openweathermap.org/api)
2. Sign up for free account
3. Get your API key from dashboard
4. Add to `.env` file

### OpenAI API (Optional)

1. Go to [OpenAI Platform](https://platform.openai.com/)
2. Create account and add billing
3. Generate API key
4. Add to `.env` file

## 🧪 Testing

Run tests with:
```bash
pytest tests/
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License.

## 🆘 Support

- 📧 Email: support@wanderwise.com
- 💬 Discord: [WanderWise Community]
- 📖 Documentation: [Full Docs]

## 🙏 Acknowledgments

- Foursquare for location data
- Streamlit for the amazing framework
- OpenAI and Ollama for AI capabilities
- The open-source community

---

**Happy Traveling! 🌍✈️**
