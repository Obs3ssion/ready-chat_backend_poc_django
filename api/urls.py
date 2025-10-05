from django.urls import path
from .views import health, weather_lookup

urlpatterns = [
    path('health/', health, name='health'),
    path('weather/', weather_lookup, name='weather_lookup'),
]
