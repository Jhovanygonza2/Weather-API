# Weather Project API

Este es un proyecto de Django utilizando Django REST Framework (DRF) que consume la API externa de 7Timer y expone los datos meteorológicos procesados a través de su propio endpoint REST.

## Requisitos

- Python 3.8+
- Entorno virtual (recomendado)

## Instalación

1. **Activar el entorno virtual** (si estás en Windows usando PowerShell):
   ```powershell
   .\venv\Scripts\activate
   ```

2. **Instalar dependencias**:
   Las dependencias requeridas ya deberían estar instaladas en tu entorno si ejecutaste el setup inicial, pero por si acaso, puedes verificar:
   ```bash
   pip install django djangorestframework requests
   ```

3. **Ejecutar migraciones**:
   ```bash
   python manage.py migrate
   ```

4. **Levantar el servidor local**:
   ```bash
   python manage.py runserver
   ```

## Uso de la API

La API expone un endpoint principal para consultar el estado del clima basado en latitud y longitud.

**Endpoint:**
`GET http://localhost:8000/api/weather/`

**Parámetros Opcionales:**
- `lat`: Latitud (por defecto `23.1`)
- `lon`: Longitud (por defecto `113.2`)

**Ejemplo de consulta:**
`http://localhost:8000/api/weather/?lat=19.43&lon=-99.13` (Ciudad de México)

**Respuesta Exitosa (JSON):**
```json
{
  "init_time": "2023050100",
  "location": {
    "lat": 19.43,
    "lon": -99.13
  },
  "pronosticos": [
    {
      "timepoint": 3,
      "temperatura": 26,
      "humedad": 8,
      "nubosidad": 2,
      "viento": {
        "direction": "S",
        "speed": 2
      }
    }
  ]
}
```

## Características Adicionales
- **Manejo de Errores**: Controla fallos en la conexión a la API externa (timeout) y errores de parsing del JSON.
- **Caché**: Implementa caché local de 15 minutos en memoria por defecto (en `cache.set()`) usando una llave combinada de `lat` y `lon`, lo que reduce drásticamente el tiempo de respuesta en peticiones repetidas.
- **Validaciones**: Se asegura de que los parámetros enviados sean numéricos y los formatea adecuadamente.
