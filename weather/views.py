from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.core.cache import cache
import requests
from requests.exceptions import RequestException
from .serializers import WeatherDataSerializer

class WeatherView(APIView):
    """
    API View para consultar datos de clima a la API externa de 7Timer.
    Soporta parámetros 'lat' y 'lon'.
    Incluye caché para reducir llamadas externas.
    """
    def get(self, request):
        # Obtener latitud y longitud, con valores por defecto
        lat = request.query_params.get('lat', '23.1')
        lon = request.query_params.get('lon', '113.2')
        
        # Validar parámetros numéricos
        try:
            lat = float(lat)
            lon = float(lon)
        except ValueError:
            return Response(
                {"error": "Parámetros de latitud o longitud inválidos. Deben ser numéricos."}, 
                status=status.HTTP_400_BAD_REQUEST
            )

        # Checar caché
        cache_key = f"weather_data_{lat}_{lon}"
        cached_data = cache.get(cache_key)

        if cached_data:
            return Response(cached_data, status=status.HTTP_200_OK)

        # Construir petición
        url = "https://www.7timer.info/bin/astro.php"
        params = {
            "lon": lon,
            "lat": lat,
            "ac": 0,
            "unit": "metric",
            "output": "json",
            "tzshift": 0
        }

        # Realizar petición y manejar errores
        try:
            # Timeout configurado para evitar bloqueos prolongados si la API externa falla
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
        except RequestException as e:
            return Response(
                {"error": "Error de comunicación con la API de clima externa (7Timer).", "details": str(e)},
                status=status.HTTP_503_SERVICE_UNAVAILABLE
            )
        except ValueError:
            return Response(
                {"error": "La respuesta de la API externa no es un JSON válido."},
                status=status.HTTP_502_BAD_GATEWAY
            )

        # Procesar datos
        dataseries = data.get("dataseries", [])
        
        # Serializar solo los campos requeridos
        serializer = WeatherDataSerializer(dataseries, many=True)
        
        # Estructurar respuesta final
        serialized_data = {
            "init_time": data.get("init"),
            "location": {
                "lat": lat,
                "lon": lon
            },
            "pronosticos": serializer.data
        }

        # Guardar en caché por 15 minutos (900 segundos)
        cache.set(cache_key, serialized_data, timeout=900)

        return Response(serialized_data, status=status.HTTP_200_OK)
