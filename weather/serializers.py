from rest_framework import serializers

class WindSerializer(serializers.Serializer):
    direction = serializers.CharField(required=False)
    speed = serializers.IntegerField(required=False)

class WeatherDataSerializer(serializers.Serializer):
    timepoint = serializers.IntegerField(required=False)
    temperatura = serializers.IntegerField(source='temp2m')
    humedad = serializers.IntegerField(source='rh2m')
    nubosidad = serializers.IntegerField(source='cloudcover')
    viento = WindSerializer(source='wind10m')
