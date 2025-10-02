from jinja2 import Template
from ..models.order import Order
from datetime import datetime


class DocumentGenerator:
    def generate_invoice(self, order: Order) -> str:
        invoice_template = """
        СЧЕТ № {{ order.id }} от {{ date }}

        Поставщик: Мебельная компания "Комфорт"
        ИНН 1234567890, КПП 123401001
        Адрес: г. Тула, ул. Примерная, д. 1

        Покупатель: {{ order.customer_name }}
        Телефон: {{ order.customer_phone }}
        Адрес доставки: {{ order.delivery_address }}

        Товары:
        {% for item in order.items %}
        {{ item.product.name }} - {{ item.quantity }} шт. x {{ item.price }} руб. = {{ item.quantity * item.price }} руб.
        {% endfor %}

        Итого: {{ order.total_amount }} руб.

        Доставка: {{ delivery_cost }} руб.
        Общая сумма: {{ order.total_amount + delivery_cost }} руб.

        Подпись: ____________________
        """

        template = Template(invoice_template)
        return template.render(
            order=order,
            date=datetime.now().strftime("%d.%m.%Y"),
            delivery_cost=order.delivery_cost
        )