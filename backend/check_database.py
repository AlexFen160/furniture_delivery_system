# backend/check_database.py
from app.database import SessionLocal, engine
from app.models import Base, Product, Category, Order, OrderItem

# Создаем таблицы
Base.metadata.create_all(bind=engine)

# Создаем сессию
db = SessionLocal()

# Проверяем, что таблицы пусты (или выводим содержимое)
try:
    categories_count = db.query(Category).count()
    products_count = db.query(Product).count()
    orders_count = db.query(Order).count()
    order_items_count = db.query(OrderItem).count()

    print("✅ Таблицы созданы успешно!")
    print(f"📊 Статистика базы данных:")
    print(f"   Категории: {categories_count}")
    print(f"   Продукты: {products_count}")
    print(f"   Заказы: {orders_count}")
    print(f"   Элементы заказов: {order_items_count}")

    # Если есть категории, выведем их
    if categories_count > 0:
        print("\n📁 Список категорий:")
        for category in db.query(Category).all():
            print(f"   - {category.name} (id: {category.id})")

    # Если есть продукты, выведем их
    if products_count > 0:
        print("\n🛍️ Список продуктов:")
        for product in db.query(Product).all():
            print(f"   - {product.name} (id: {product.id}, цена: {product.price} руб.)")

except Exception as e:
    print(f"❌ Ошибка при проверке базы данных: {e}")
finally:
    db.close()