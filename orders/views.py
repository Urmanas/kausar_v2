from django.shortcuts import render
from decimal import Decimal
from django.http import JsonResponse
from django.views.decorators.http import require_POST

from django.db import transaction

from menu.models import Product
from .models import Order, OrderItem


@require_POST
def create_order(request):
    customer_name = request.POST.get('customer_name', '').strip()
    phone = request.POST.get('phone', '').strip()
    order_type = request.POST.get('order_type', '')

    if not customer_name or not phone:
        return JsonResponse({
            'error': 'Заполните имя и телефон'
        }, status=400)

    if order_type not in ['pickup', 'table']:
        return JsonResponse({
            'error': 'Неверный тип заказа'
        }, status=400)

    return JsonResponse({
        'message': 'Данные проверены успешно'
    })