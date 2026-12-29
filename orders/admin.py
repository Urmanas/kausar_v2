from django.contrib import admin 
from .models import Order, OrderItem

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'customer_name',
        'phone',
        'order_type',
        'status',
        'total_price',
        'created_at',
    )

    list_filter = ('status', 'order_type', 'created_at')

    search_fields = ('customer_name', 'phone')

    inlines = [OrderItemInline]