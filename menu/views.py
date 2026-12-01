from django.shortcuts import render

from .models import Product

def menu_list(request):
    products = Product.objects.filter(
        is_available = True
    )

    context = {
        "products": products,
    }

    return render(request, 'menu/menu_list.html', context)