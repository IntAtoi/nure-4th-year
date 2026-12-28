import requests
from requests.auth import HTTPBasicAuth

BASE_URL = 'http://127.0.0.1:5000/items'
auth = HTTPBasicAuth('admin', '1111')

print("=== 1. Отримання всіх товарів ===")
response = requests.get(BASE_URL, auth=auth)
print(f"Status: {response.status_code}")
print(response.json())

print("\n=== 2. Додавання нового товару ===")
new_item = {
    "id": 3,
    "name": "Keyboard",
    "price": 75.00,
    "color": "black",
    "size": "full-size"
}
response = requests.post(BASE_URL, json=new_item, auth=auth)
print(f"Status: {response.status_code}")
print(response.json())

print("\n=== 3. Отримання товару з ID = 3 ===")
response = requests.get(f"{BASE_URL}/3", auth=auth)
print(f"Status: {response.status_code}")
print(response.json())

print("\n=== 4. Оновлення товару з ID = 3 ===")
updated_data = {
    "price": 69.99,
    "color": "white"
}
response = requests.put(f"{BASE_URL}/3", json=updated_data, auth=auth)
print(f"Status: {response.status_code}")
print(response.json())

print("\n=== 5. Видалення товару з ID = 3 ===")
response = requests.delete(f"{BASE_URL}/3", auth=auth)
print(f"Status: {response.status_code}")
print(response.json())

print("\n=== 6. Перевірка каталогу після видалення ===")
response = requests.get(BASE_URL, auth=auth)
print(f"Status: {response.status_code}")
print(response.json())