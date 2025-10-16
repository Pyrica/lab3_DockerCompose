import requests


url = "http://server:5000/file"

try:
    print("Подключаюсь к серверу...")
    response = requests.get(url, timeout=10)
    if response.status_code == 200:
        print("\n=== Ответ от сервера ===\n")
        print(response.text)
        print("\n========================\n")
    else:
        print(f"Ошибка: {response.status_code}")
except Exception as e:
    print("Не удалось подключиться к серверу:", e)
