from flask import Flask, request, jsonify
from dotenv import load_dotenv
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
import redis
import requests
import os
import json

load_dotenv()
app = Flask(__name__)

limiter=Limiter(
    get_remote_address,
    app=app,
    default_limits=["10 per minute"]   
)

r=redis.Redis(
    host=os.getenv("REDIS_HOST"),
    port=os.getenv("REDIS_PORT"),
    db=os.getenv("REDIS_DB"),
    decode_responses=True
)

API_KEY=os.getenv("API_KEY")
@app.route("/")
def home():
    return "Weather API is running!"

@app.route("/weather")
@limiter.limit("5 per minute")
def get_weather():
    city=request.args.get("city")

    if not city:
        return jsonify({"error": "City parameter is required"}), 400
    
    cache_key=city.lower()

    cache_data=r.get(cache_key)

    if cache_data:
        return jsonify({
            "source": "cache", 
            "data": json.loads(cache_data)
            })
    
    try:
        url=f"https://weather.visualcrossing.com/VisualCrossingWebServices/rest/services/timeline/{city}?unitGroup=metric&key={API_KEY}&contentType=json"

        response=requests.get(url)

        if response.status_code!=200:
            return jsonify({"error": "Invalid city or api issue"}), 404
        
        data=response.json()

        result={
            "city": city,
            "temprature": data["currentConditions"]["temp"],
            "conditions": data["currentConditions"]["conditions"],
            "humidity": data["currentConditions"]["humidity"]
        }

        #setting in cache for 12 hours
        r.set(cache_key, json.dumps(result), ex=43200)

        return jsonify({
            "source": "api",
            "data": result
        })
    
    except Exception as e:
        return jsonify({"error": "An error occurred while fetching weather data"}), 500 
    
if __name__=="__main__":
    app.run(debug=True)