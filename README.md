# Weather LLM API

This project is a Python-based API that integrates:
- python
- FastAPI
- Ollama (llama3)
- OpenWeather API

# Features
- Chat endpoint powered by a local LLM
- Weather tool integration
- Automatic tool calling for weather queries

# Setup Instructions

1. Install dependencies:
install -requirements.txt
2. start ollama - ollama serve
3. ollama pull llama3
4. Run the API - uvicorn main:app --reload