from fastapi import FastAPI
import requests
from weather import get_weather
app = FastAPI()
def call_ollama(prompt: str):
    url = "http://localhost:11434/api/generate"

    payload = {
        "model": "llama3",
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(url, json=payload)
    return response.json()["response"]

@app.get("/")
def home():
    return {"message": "API is running successfully"}

@app.get("/weather/{city}")
def weather(city: str):
    return get_weather(city)

@app.post("/chat")
def chat(prompt: str):

   
    if "weather" in prompt.lower():
        city = prompt.split()[-1]

       
        weather_data = get_weather(city)

        
        final_prompt = (
            f"Weather data: {weather_data}. "
            "Explain this in simple English."
        )

        reply = call_ollama(final_prompt)
        return {"response": reply}

    
    reply = call_ollama(prompt)
    return {"response": reply}