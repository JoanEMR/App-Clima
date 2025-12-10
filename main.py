# main.py
import os
import flet as ft
from dotenv import load_dotenv

from services.weather_service import WeatherService, save_to_history, load_history
from components.search_bar import SearchBar
from components.weather_card import WeatherCard
from components.forecast_card import ForecastCard

load_dotenv()

APP_TITLE = "Clima App"
DEFAULT_CITY = "Envigado"

def main(page: ft.Page):
    page.title = APP_TITLE
    page.window_width = 900
    page.window_height = 700
    page.padding = 20
    page.scroll = ft.ScrollMode.ADAPTIVE

    service = WeatherService()
    weather_card = WeatherCard()
    forecast_card = ForecastCard()

    # Estado
    current_unit = "metric"

    # Componentes UI
    search_bar = SearchBar(on_search=lambda city: search(city))
    
    unit_toggle = ft.SegmentedButton(
        selected={"metric"},
        on_change=lambda e: toggle_unit(list(e.data)[0]),
        segments=[
            ft.Segment(value="metric", label=ft.Text("°C")),
            ft.Segment(value="imperial", label=ft.Text("°F")),
        ],
        allow_empty_selection=False
    )

    history_col = ft.Column(spacing=5, scroll=ft.ScrollMode.AUTO, height=100)

    error_message = ft.Text("", color="red", visible=False)
    loading = ft.ProgressRing(visible=False)

    def toggle_unit(unit_value: str):
        nonlocal current_unit
        current_unit = unit_value
        if hasattr(page, "_last_searched_city") and page._last_searched_city:
            search(page._last_searched_city)

    def update_history_ui():
        history_col.controls.clear()
        history = load_history()
        for city in history:
            btn = ft.TextButton(
                city,
                on_click=lambda e, c=city: search(c),
                style=ft.ButtonStyle(color="blue")  # ✅ string en minúsculas
            )
            history_col.controls.append(btn)
        page.update()

    def search(city_name: str):
        city_name = city_name.strip()
        if not city_name:
            return

        page._last_searched_city = city_name
        save_to_history(city_name)
        update_history_ui()

        loading.visible = True
        error_message.visible = False
        page.update()

        weather = service.get_weather(city_name, units=current_unit)
        forecast = service.get_forecast(city_name, units=current_unit)

        loading.visible = False

        if weather and "error" not in weather:
            weather_card.update_weather(weather, unit=current_unit)
            if forecast:
                forecast_card.update_forecast(forecast)
            else:
                forecast_card.update_forecast([])
        else:
            weather_card.show_error("No se pudo obtener el clima. Verifica tu conexión o el nombre de la ciudad.")
            forecast_card.update_forecast([])

        page.update()

    # Layout
    layout = ft.Column([
        ft.Text(APP_TITLE, size=30, weight=ft.FontWeight.BOLD),
        ft.Divider(),
        ft.Row([ft.Text("Unidad:"), unit_toggle], alignment=ft.MainAxisAlignment.START),
        ft.Divider(),
        search_bar.control,
        loading,
        error_message,
        weather_card.card,
        ft.Text("Historial de búsquedas", size=16, weight=ft.FontWeight.BOLD),
        history_col,
        forecast_card.card
    ], spacing=12, horizontal_alignment=ft.CrossAxisAlignment.CENTER)

    page.add(layout)
    update_history_ui()

    # Cargar ciudad por defecto
    if DEFAULT_CITY:
        search(DEFAULT_CITY)

if __name__ == "__main__":
    ft.app(target=main)