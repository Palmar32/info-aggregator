import requests
from datetime import datetime
import json

class WeatherClient:
    def __init__(self, city: str, lat: float, lon: float, user_agent: str = "InfoAggregator/1.0"):
        self.city = city
        self.lat = lat
        self.lon = lon
        self.base_url = "https://api.open-meteo.com/v1/forecast"
        self.session = requests.Session()
        self.session.headers.update({"User-Agent": user_agent})


    def fetch_weather(self) -> dict | None:
        params = {"latitude": self.lat, "longitude": self.lon, "current_weather": "true"}
        try:
            response = self.session.get(self.base_url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
            current = data["current_weather"]
            return {"city": self.city, "temperature": current["temperature"], "windspeed": current["windspeed"]}
        except requests.RequestException as e:
            print(f"Ошибка запроса погоды: {e}")
            return None
        except KeyError as e:
            print(f"Ошибка формата ответа: {e}")
            return None

class CurrencyClient:
    def __init__(self, user_agent : str = "InfoAggregator/1.0"):
        self.url = "https://open.er-api.com/v6/latest/RUB"
        self.session = requests.Session()
        self.session.headers.update({"User-Agent": user_agent})

    def fetch_rates(self, codes: tuple = ("USD", "EUR", "CNY")) -> dict | None:
        try:
            response = self.session.get(self.url, timeout=10)
            response.raise_for_status()
            data = response.json()
            valutes = data["rates"]
            rates = {}
            for code in codes:
                if code in valutes:
                    rates[code] = round(1 / valutes[code], 2)
            return rates
        except requests.RequestException as e:
            print(f"Ошибка запроса курса валют: {e}")
            return None
        except KeyError as e:
            print(f"Ошибка формата ответа: {e}")
            return None

def save_report(weather: dict | None, rates: dict | None, filename: str = "report.json") -> None:
    report = {"timestamp": datetime.now().strftime("%d.%m.%Y %H:%M"), "weather": weather, "rates": rates}
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)
    print(f"Отчет сохранен в {filename}")

def print_report(weather: dict | None, rates: dict | None) -> None:
    now = datetime.now().strftime("%d.%m.%Y %H:%M")
    print(f"Статистика {now}")
    if weather:
        print(f"Город: {weather['city']}, температура: {weather['temperature']}°C, скорость ветра: {weather['windspeed']} км/ч")
    else:
        print("Погода: нет данных")
    if rates:
        print("Курсы валют:")
        for code, rate in rates.items():
            print(f" {code}: {rate} ₽")
    else:
        print("Курсы валют: нет данных")

if __name__ == "__main__":
    c = CurrencyClient()
    w = WeatherClient("Москва", 55.75, 37.61)
    weather = w.fetch_weather()
    rates = c.fetch_rates()
    print_report(weather, rates)
    save_report(weather, rates)