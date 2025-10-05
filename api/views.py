import json
import requests
from django.http import JsonResponse, HttpResponseBadRequest, HttpResponseNotAllowed
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def health(request):
    if request.method != 'GET':
        return HttpResponseNotAllowed(['GET'])
    return JsonResponse({'status': 'ok'})

@csrf_exempt
def weather_lookup(request):
    """
    POST /api/weather/
    Input JSON: { "city": "Boston" }
    Uses Open-Meteo Geocoding and Forecast APIs to return current weather.
    """
    if request.method != 'POST':
        return HttpResponseNotAllowed(['POST'])

    try:
        payload = json.loads(request.body.decode('utf-8')) if request.body else {}
    except json.JSONDecodeError:
        return HttpResponseBadRequest('Invalid JSON body')

    city = (payload.get('city') or '').strip()
    if not city:
        return HttpResponseBadRequest('Missing required field: city')

    # Geocoding request
    geo_url = 'https://geocoding-api.open-meteo.com/v1/search'
    geo_params = {'name': city, 'count': 1}
    geo_resp = requests.get(geo_url, params=geo_params, timeout=10)
    if geo_resp.status_code != 200:
        return JsonResponse({'error': 'geocoding_error', 'details': geo_resp.text}, status=502)
    geo = geo_resp.json()
    if not geo.get('results'):
        return JsonResponse({'error': 'not_found', 'message': f'City not found: {city}'}, status=404)

    rec = geo['results'][0]
    lat, lon = rec['latitude'], rec['longitude']

    # Weather request
    wx_url = 'https://api.open-meteo.com/v1/forecast'
    wx_params = {'latitude': lat, 'longitude': lon, 'current_weather': True}
    wx_resp = requests.get(wx_url, params=wx_params, timeout=10)
    if wx_resp.status_code != 200:
        return JsonResponse({'error': 'weather_error', 'details': wx_resp.text}, status=502)

    current = wx_resp.json().get('current_weather', {})
    return JsonResponse({
        'city': rec.get('name'),
        'country': rec.get('country_code'),
        'latitude': lat,
        'longitude': lon,
        'current_weather': current
    })
