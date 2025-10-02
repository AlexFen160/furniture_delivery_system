import requests
import json


class FurnitureAPITester:
    def __init__(self, base_url="http://localhost:8000"):
        self.base_url = base_url
        self.session = requests.Session()

    def print_response(self, response, title):
        print(f"\n{'=' * 50}")
        print(f"📋 {title}")
        print(f"{'=' * 50}")
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            print("Response:", json.dumps(response.json(), indent=2, ensure_ascii=False))
        else:
            print("Error:", response.text)
        return response.status_code == 200

    def test_all(self):
        print("🚀 Начинаем комплексное тестирование Furniture Delivery System")

        # 1. Проверка здоровья
        response = self.session.get(f"{self.base_url}/health")
        self.print_response(response, "Health Check")

        # 2. Тестирование продуктов
        self.test_products()

        # 3. Тестирование заказов
        self.test_orders()

        # 4. Тестирование доставки
        self.test_delivery()

    def test_products(self):
        print("\n🛍️ ТЕСТИРОВАНИЕ ПРОДУКТОВ")

        # Создание тестовых категорий
        categories = [
            {"name": "Диваны", "description": "Мягкая мебель"},
            {"name": "Столы", "description": "Обеденные и рабочие столы"}
        ]

        for category in categories:
            response = self.session.post(f"{self.base_url}/api/catalog/categories/", json=category)
            self.print_response(response, f"Create Category: {category['name']}")

        # Создание тестовых продуктов
        products = [
            {
                "name": "Диван угловой 'Комфорт'",
                "description": "Угловой диван с механизмом раскладывания",
                "category_id": 1,
                "price": 45000.0,
                "cost_price": 30000.0,
                "weight": 85.5,
                "length": 280.0,
                "width": 180.0,
                "height": 90.0,
                "sku": "DIV-001",
                "stock_quantity": 10,
                "min_stock_level": 2
            },
            {
                "name": "Обеденный стол 'Семейный'",
                "description": "Деревянный обеденный стол",
                "category_id": 2,
                "price": 15000.0,
                "cost_price": 10000.0,
                "weight": 25.0,
                "length": 160.0,
                "width": 90.0,
                "height": 75.0,
                "sku": "STL-001",
                "stock_quantity": 5,
                "min_stock_level": 1
            }
        ]

        for product in products:
            response = self.session.post(f"{self.base_url}/api/catalog/products/", json=product)
            self.print_response(response, f"Create Product: {product['name']}")

        # Получение всех продуктов
        response = self.session.get(f"{self.base_url}/api/catalog/products/")
        self.print_response(response, "Get All Products")

    def test_orders(self):
        print("\n📦 ТЕСТИРОВАНИЕ ЗАКАЗОВ")

        # Создание заказа
        order_data = {
            "customer_name": "Петров Иван Сергеевич",
            "customer_phone": "+79161234567",
            "customer_email": "petrov@example.com",
            "delivery_address": "г. Москва, ул. Ленина, д. 15, кв. 42",
            "total_amount": 60000.0,
            "delivery_cost": 1500.0,
            "notes": "Просьба позвонить за час до доставки",
            "items": [
                {
                    "product_id": 1,
                    "quantity": 1,
                    "price": 45000.0
                },
                {
                    "product_id": 2,
                    "quantity": 1,
                    "price": 15000.0
                }
            ]
        }

        response = self.session.post(f"{self.base_url}/api/orders/", json=order_data)
        self.print_response(response, "Create Order")

        # Получение всех заказов
        response = self.session.get(f"{self.base_url}/api/orders/")
        self.print_response(response, "Get All Orders")

    def test_delivery(self):
        print("\n🚚 ТЕСТИРОВАНИЕ ДОСТАВКИ")

        delivery_calc = {
            "address": "г. Москва, ул. Ленина, д. 15",
            "total_weight": 110.5,  # вес двух товаров
            "floor": 4,
            "has_elevator": False
        }

        response = self.session.post(f"{self.base_url}/api/delivery/calculate", json=delivery_calc)
        self.print_response(response, "Calculate Delivery Cost")


if __name__ == "__main__":
    tester = FurnitureAPITester()
    tester.test_all()