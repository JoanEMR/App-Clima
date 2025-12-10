from typing import Optional
self.error_text.value = msg
self.error_text.visible = True
self.page.update()
#aqui vive la UI completa

def _hide_error(self):
self.error_text.visible = False
self.page.update()


def _refresh_history(self):
self.history_list.controls.clear()
for city in self.api.get_history():
btn = ft.TextButton(city, on_click=lambda e, c=city: self.search(c))
self.history_list.controls.append(btn)
self.page.update()


def _render_weather(self, data: dict):
self.weather_card.controls.clear()
name = data.get('name', '')
country = data.get('sys', {}).get('country', '')
temp = data.get('main', {}).get('temp')
humidity = data.get('main', {}).get('humidity')
desc = data.get('weather', [{}])[0].get('description', '')
icon = data.get('weather', [{}])[0].get('icon', '')


self.weather_card.controls.append(ft.Text(f"{name}, {country}", size=24, weight=ft.FontWeight.BOLD))
self.weather_card.controls.append(ft.Row([ft.Text(get_weather_icon(icon), size=60), ft.Column([ft.Text(format_temperature(temp, self.unit), size=40), ft.Text(capitalize_first(desc))])], alignment=ft.MainAxisAlignment.SPACE_AROUND))
self.weather_card.controls.append(ft.Row([ft.Column([ft.Text('Humedad'), ft.Text(f"{humidity}%")]),], alignment=ft.MainAxisAlignment.SPACE_AROUND))


self.page.update()


def _render_forecast(self, forecast_data: dict):
# opcional: resumir por día
pass


def _on_search(self, e: Optional[ft.ControlEvent]):
city = self.search_field.value.strip() if self.search_field else ''
if not city:
self._show_error('Escribe el nombre de una ciudad')
return
self.search(city)


def search(self, city_name: str):
self._hide_error()
self._set_loading(True)
try:
data = self.api.get_current(city_name, units=self.unit)
self._render_weather(data)
# intentar forecast
try:
fdata = self.api.get_forecast(city_name, units=self.unit)
self._render_forecast(fdata)
except NetworkError:
pass
self._refresh_history()
except NetworkError as ex:
self._show_error(str(ex))
finally:
self._set_loading(False)