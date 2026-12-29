from django.db import models

class Order(models.Model):
    ORDER_TYPES = [
        ('pickup', 'Самовывоз'),
        ('table', 'За столиком'),
    ]

    STATUS_CHOICES = [
        ('new', 'Новый'),
        ('accepted', 'Принят'),
        ('preparing', 'Готовится'),
        ('ready', 'Готов'),
        ('completed', 'Завершен'),
        ('cancelled', 'Отменен')
    ]

    customer_name = models.CharField(max_length=100)

    phone = models.CharField(max_length=20)

    order_type = models.CharField(
        max_length=10,
        choices = ORDER_TYPES
    )

    table_number = models.PositiveIntegerField(
        blank=True,
        null=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='new'
    )

    total_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Заказ№{self.id} - {self.customer_name}"


class OrderItem(models.Model):

    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')

    product = models.ForeignKey('menu.Product', on_delete=models.PROTECT)

    quantity = models.PositiveIntegerField(default=1)

    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.product.name} x {self.quantity}"