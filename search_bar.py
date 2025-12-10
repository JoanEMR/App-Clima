# components/search_bar.py
import flet as ft
#from flet import icons

class SearchBar:
    def __init__(self, on_search):
        self.on_search = on_search

        self.search_input = ft.TextField(
            hint_text="Buscar ciudad...",
            expand=True
        )

        self.search_button = ft.ElevatedButton(
            "Buscar",
            icon="search",
            on_click=self._on_click
        )

        # El control público que agregarás al layout es .control
        self.control = ft.Row([self.search_input, self.search_button], spacing=10)

    def _on_click(self, e):
        city = (self.search_input.value or "").strip()
        if city:
            self.on_search(city)
