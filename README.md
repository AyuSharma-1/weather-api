# Weather API

A Flask-based REST API that provides real-time weather data with Redis caching.

## Overview

This Weather API fetches current weather information for any city using the Visual Crossing Weather API. It implements Redis caching to reduce API calls and improve response times.

## Features

- **Real-time Weather Data**: Fetches current temperature, conditions, and humidity
- **Redis Caching**: Caches responses for 12 hours to minimize API calls
- **Rate Limiting**: Built-in rate limiting to prevent abuse
- **RESTful Endpoints**: Clean JSON responses

## Tech Stack

| Component     | Technology          |
| ------------- | ------------------- |
| Framework     | Flask 3.1.3         |
| Caching       | Redis 7.4.0         |
| Rate Limiting | Flask-Limiter 4.1.1 |
| HTTP Client   | Requests 2.33.1     |
| Environment   | python-dotenv 1.2.2 |

## Project Structure

```
weather-api/
├── app.py              # Main Flask application
├── requirements.txt    # Python dependencies
├── README.md           # This file
└── utils/              # Utility modules (if any)
```

## Installation

1. **Clone the repository**

   ```bash
   git clone <repository-url>
   cd weather-api
   ```

2. **Create a virtual environment**

   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   # source venv/bin/activate  # Linux/Mac
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**

   Create a `.env` file in the project root with the following variables:

   ```env
   REDIS_HOST=localhost
   REDIS_PORT=6379
   REDIS_DB=0
   API_KEY=your_visual_crossing_api_key
   ```

5. **Start Redis**

   Make sure Redis is running on your system:

   ```bash
   redis-server
   ```

6. **Run the application**

   ```bash
   python app.py
   ```

   The API will be available at `http://localhost:5000`

## API Endpoints

### 1. Home Endpoint

```
GET /
```

**Description**: Health check endpoint

**Response**:

```json
"Weather API is running!"
```

---

### 2. Weather Endpoint

```
GET /weather?city=<city_name>
```

**Description**: Get current weather data for a specified city

**Query Parameters**:

| Parameter | Type   | Required | Description                         |
| --------- | ------ | -------- | ----------------------------------- |
| `city`    | string | Yes      | Name of the city to get weather for |

**Response** (from API):

```json
{
  "source": "api",
  "data": {
    "city": "London",
    "temprature": 15.5,
    "conditions": "Partly cloudy",
    "humidity": 72
  }
}
```

**Response** (from Cache):

```json
{
  "source": "cache",
  "data": {
    "city": "London",
    "temprature": 15.5,
    "conditions": "Partly cloudy",
    "humidity": 72
  }
}
```

**Error Responses**:

- **400 Bad Request** (Missing city parameter):

  ```json
  {
    "error": "City parameter is required"
  }
  ```

- **404 Not Found** (Invalid city or API issue):

  ```json
  {
    "error": "Invalid city or api issue"
  }
  ```

- **500 Internal Server Error**:
  ```json
  {
    "error": "An error occurred while fetching weather data"
  }
  ```

## Rate Limiting

| Endpoint   | Limit                            |
| ---------- | -------------------------------- |
| `/`        | 10 requests per minute (default) |
| `/weather` | 5 requests per minute            |

## Caching Strategy

- **Cache Duration**: 12 hours (43200 seconds)
- **Cache Key**: City name in lowercase (e.g., `london`)
- **Cache Source**: Responses include `"source": "cache"` or `"source": "api"`

## Example Usage

### Using cURL

```bash
# Get weather for London
curl "http://localhost:5000/weather?city=London"

# Get weather for New York
curl "http://localhost:5000/weather?city=New%20York"
```

### Using Python

```python
import requests

response = requests.get("http://localhost:5000/weather?city=London")
print(response.json())
```

### Using JavaScript (fetch)

```javascript
fetch("http://localhost:5000/weather?city=London")
  .then((response) => response.json())
  .then((data) => console.log(data));
```

## Environment Variables

| Variable     | Description             | Default     |
| ------------ | ----------------------- | ----------- |
| `REDIS_HOST` | Redis server hostname   | `localhost` |
| `REDIS_PORT` | Redis server port       | `6379`      |
| `REDIS_DB`   | Redis database number   | `0`         |
| `API_KEY`    | Visual Crossing API key | (required)  |

## Dependencies

```
blinker==1.9.0
certifi==2026.4.22
charset-normalizer==3.4.7
click==8.3.3
colorama==0.4.6
Deprecated==1.3.1
Flask==3.1.3
Flask-Limiter==4.1.1
idna==3.13
itsdangerous==2.2.0
Jinja2==3.1.6
limits==5.8.0
MarkupSafe==3.0.3
ordered-set==4.1.0
packaging==26.2
python-dotenv==1.2.2
redis==7.4.0
requests==2.33.1
typing_extensions==4.15.0
urllib3==2.6.3
Werkzeug==3.1.8
wrapt==2.1.2
```

## Troubleshooting

### Redis Connection Error

- Ensure Redis is installed and running
- Check `REDIS_HOST` and `REDIS_PORT` in `.env`

### API Key Error

- Get a free API key from [Visual Crossing](https://www.visualcrossing.com/weather-api)
- Add it to the `API_KEY` variable in `.env`

### Rate Limit Exceeded

- Wait for the rate limit to reset
- Default: 5 requests per minute for `/weather`

## License

MIT License

## Author

[Your Name]

## Version

1.0.0

## Project Link
https://roadmap.sh/projects/weather-api-wrapper-service