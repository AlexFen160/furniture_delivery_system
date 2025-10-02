import requests
import json

BASE_URL = "http://localhost:8000"


def test_health():
    """Тест здоровья приложения"""
    response = requests.get(f"{BASE_URL}/health")
    print("Health Check:", response.status_code, response.json())
    return response.status_code == 200


def test_products():
    """Тест продуктов"""
    # Получить все продукты
    response = requests.get(f"{BASE_URL}/products/")
    print("All Products:", response.status_code, response.json())

    # Создать новый продукт
    new_product = {
        "name": "Тестовый диван",
        "price": 25000.0,
        "stock_quantity": 5
    }
    response = requests.post(f"{BASE_URL}/products/", json=new_product)
    print("Create Product:", response.status_code, response.json())

    return response.status_code == 200


def test_orders():
    """Тест заказов"""
    # Создать заказ
    new_order = {
        "customer_name": "Иван Тестовый",
        "customer_phone": "+79161112233",
        "delivery_address": "г. Тест, ул. Тестовая, д. 1",
        "total_amount": 25000.0,
        "items": [
            {
                "product_id": 1,
                "quantity": 1,
                "price": 25000.0
            }
        ]
    }
    response = requests.post(f"{BASE_URL}/orders/", json=new_order)
    print("Create Order:", response.status_code, response.json())
    return response.status_code == 200


if __name__ == "__main__":
    print("🧪 Начинаем тестирование API...")

    # Запускаем тесты
    tests = [
        test_health(),
        test_products(),
        test_orders()
    ]

    print(f"\n📊 Результаты: {sum(tests)}/{len(tests)} тестов пройдено")

    if all(tests):
        print("✅ Все тесты прошли успешно!")
    else:
        print("❌ Некоторые тесты не прошли")