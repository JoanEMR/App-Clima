# components/forecast_card.py
import flet as ft

class ForecastCard:
    def __init__(self):
        self.title = ft.Text("Pronóstico 5 días", size=18, weight=ft.FontWeight.BOLD)
        self.items_col = ft.Column()
        self.card = ft.Card(content=ft.Container(content=ft.Column([self.title, self.items_col], spacing=8), padding=12), elevation=3)

    def update_forecast(self, forecast_list):
        self.items_col.controls.clear()
        if not forecast_list:
            self.items_col.controls.append(ft.Text("No hay datos de pronóstico."))
        else:
            for item in forecast_list:
                date = item.get("date", "")
                temp = item.get("temp", "--")
                desc = item.get("description", "")
                row = ft.Row([
                    ft.Text(date, width=100),
                    ft.Text(f"{temp}°", width=60),
                    ft.Text(desc, expand=True)
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)
                self.items_col.controls.append(row)
        self.card.update()
