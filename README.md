# Info-Aggregator
Консольная утилита на Python для сбора актуальной погоды по координатам и курсов валют к рублю через публичные API

## Что умеет
- Обращение к сайтам через `requests.Session()` с кастомным `User-Agent`
- Не падает с ошибкой, а выводит ее и продолжает работу
- Сохраняет данные в файл `report.json`
- Берет данные с сайтов Open-Meteo и ExchangeRate-API

## Стек
Python 3.x, requests

## Установка и запуск
```bash
git clone https://github.com/Palmar32/info-aggregator.git
cd info-aggregator
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

## Пример результата (report.json)
```json
{
  "timestamp": "27.11.2026 15:46",
  "weather": {
    "city": "Москва",
    "temperature": -2.2,
    "windspeed": 12.1
  },
  "rates": {
    "USD": 82.14,
    "EUR": 90.15,
    "CNY": 12.38
  }
}
```