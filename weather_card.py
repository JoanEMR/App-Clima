# components/weather_card.py
import flet as ft

class WeatherCard:
    def __init__(self):
        # elementos que actualizaremos
        self.city = ft.Text("Selecciona una ciudad", size=24, weight=ft.FontWeight.BOLD)
        self.icon = ft.Text("🌤️", size=60)
        self.temperature = ft.Text("--°C", size=48, weight=ft.FontWeight.BOLD)
        self.description = ft.Text("--", size=16)
        self.feels_like = ft.Text("--°C", size=16)
        self.humidity = ft.Text("--%", size=16)
        self.wind = ft.Text("-- km/h", size=16)
        self.error = ft.Text("", color="red", visible=False)
        self.current_unit = "metric"

        content = ft.Column([
            self.city,
            ft.Divider(),
            ft.Row([
                ft.Column([self.icon], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                ft.Column([self.temperature, self.description], horizontal_alignment=ft.CrossAxisAlignment.START),
            ], alignment=ft.MainAxisAlignment.SPACE_AROUND),
            ft.Divider(),
            ft.Row([
                ft.Column([ft.Text("Sensación", size=12), self.feels_like], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                ft.Column([ft.Text("Humedad", size=12), self.humidity], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                ft.Column([ft.Text("Viento", size=12), self.wind], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
            ], alignment=ft.MainAxisAlignment.SPACE_AROUND),
            self.error
        ], spacing=8, alignment=ft.MainAxisAlignment.CENTER)

        self.card = ft.Card(content=ft.Container(content=content, padding=20), elevation=5)

    def update_weather(self, data: dict, unit: str = "None"):
        # espera el diccionario limpio que devuelve weather_service.get_weather
        if unit is None:
            unit = self.current_unit
        else:
            self.current_unit = unit
        
        if not data:
            self.show_error("No hay datos para mostrar.")
            return

        self.error.visible = False

        city = data.get("city") or data.get("name") or ""
        self.city.value = city

        # temperatura
        temp = data.get("temp")
        if temp is not None:
            self.temperature.value = f"{int(temp)}°{'C' if unit=='metric' else 'F'}"

        self.description.value = data.get("description", "").capitalize()
        self.humidity.value = f"{data.get('humidity', '--')}%"

        # CORREGIDO: sin comillas escapadas
        self.feels_like.value = f"{data.get('feels_like', '--')}°{'C' if unit=='metric' else 'F'}"

        # viento
        wind = data.get("wind", "--")
        try:
            wind_kmh = float(wind) * 3.6
            self.wind.value = f"{wind_kmh:.1f} km/h"
        except Exception:
            self.wind.value = f"{wind} km/h"

        # icon
        icon = data.get("icon")
        if icon:
            self.icon.value = data.get("icon_emoji", self.icon.value)

        self.card.update()

    def show_error(self, msg: str):
        self.error.value = msg
        self.error.visible = True
        self.card.update()
