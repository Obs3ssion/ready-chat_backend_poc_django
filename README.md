# ReadyChatAI Backend POC (Django)

A minimal Django backend that exposes a POST endpoint and integrates a public API.

## What it does
- Exposes a POST endpoint at `/api/weather/` that accepts JSON `{ "city": "Boston" }`
- Looks up latitude and longitude using Open-Meteo Geocoding API
- Fetches current weather using Open-Meteo Forecast API
- Returns a clean JSON payload with current weather for the requested city
- Includes a GET health check at `/api/health/`

No API keys required.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver 0.0.0.0:8000
```

## Test it

Health check:
```bash
curl http://127.0.0.1:8000/api/health/
```

Weather POST:
```bash
curl -X POST http://127.0.0.1:8000/api/weather/   -H "Content-Type: application/json"   -d '{"city":"Boston"}'
```

Example response:
```json
{
  "city": "Boston",
  "country": "US",
  "latitude": 42.3584,
  "longitude": -71.0598,
  "current_weather": {
    "time": "2025-10-05T21:00",
    "interval": 900,
    "temperature": 19.2,
    "windspeed": 6.8,
    "winddirection": 240,
    "is_day": 0,
    "weathercode": 3
  }
}
```

## Deploy
This repo includes a `Procfile` and uses `gunicorn` for WSGI. You can deploy to Render, Railway, Fly.io, or Heroku-like platforms.

## Notes
- CSRF is disabled on the API endpoints for simplicity using `@csrf_exempt` since this is a proof of concept.
- For production, add authentication, rate limiting, proper error handling, and tests.
