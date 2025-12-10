# Aplicación Meteorológica con Python y Flet

Una aplicación de clima moderna, construida en **Python puro** con **Flet**, que consume datos en tiempo real de **OpenWeatherMap**, permite cambiar entre unidades (°C/°F), guarda historial de búsquedas y maneja errores de red de forma elegante.


## Funcionalidades

-  Búsqueda de ciudades por nombre
-  Visualización de clima actual: temperatura, humedad, descripción, sensación térmica, viento
-  Pronóstico de 5 días (a las 12:00 PM)
-  Historial de búsquedas recientes (persistente en `history.json`)
- /℉ Cambio dinámico entre Celsius y Fahrenheit
-  Detección automática de desconexión a Internet
-  Manejo de errores: ciudad no encontrada, API key inválida, etc.

##  Requisitos

- Python 3.11 (recomendado)
- Una cuenta gratis en [OpenWeatherMap](https://openweathermap.org/api) para obtener una **API Key**

##  Instalación y Uso

1. **Clona o descarga el proyecto**
   ```bash
   git clone https://github.com/tu-usuario/weather_app-main.git
   cd weather_app-main

   # Windows (PowerShell)
python -m venv .venv
.venv\Scripts\Activate.ps1

pip install -r requirements.txt

WEATHER_API_KEY= clave

```gitignore
# Entorno virtual
.venv/
env/