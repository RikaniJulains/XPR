import requests
import time
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

# Сесія з keep-alive
session = requests.Session()
adapter = HTTPAdapter(pool_connections=1, pool_maxsize=1, max_retries=Retry(total=0))
session.mount('https://', adapter)
session.headers.update({'Connection': 'keep-alive'})

# URL для order book BTCUSDT
symbol = "BTCUSDT"
limit = 5  # кількість рівнів у orderbook
url = f"https://api.binance.com/api/v3/depth?symbol={symbol}&limit={limit}"

# Вимірювання 3 запитів
for i in range(3):
    start = time.perf_counter()
    response = session.get(url)
    end = time.perf_counter()
    
    latency = (end - start) * 1000
    status = response.status_code
    if status == 200:
        data = response.json()
        bids = data['bids']  # список заявок на покупку
        asks = data['asks']  # список заявок на продаж
        print(f"[Запит {i+1}] Затримка: {latency:.2f} мс | Статус: {status}")
        print(f"  Top {limit} bids: {bids}")
        print(f"  Top {limit} asks: {asks}\n")
    else:
        print(f"[Запит {i+1}] Затримка: {latency:.2f} мс | Статус: {status} | Помилка\n")

# Тримаємо TCP-з’єднання активним
try:
    print("\nЗ'єднання активне. Натисни Ctrl+C для виходу.")
    while True:
        time.sleep(60)
except KeyboardInterrupt:
    print("З'єднання закрито вручну.")
finally:
    session.close()
