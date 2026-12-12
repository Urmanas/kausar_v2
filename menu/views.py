from django.shortcuts import render

from .models import Product, Category

def menu_list(request):
    products = Product.objects.filter(
        is_available = True
    ).select_related("category")

    selected_category_id = request.GET.get("category")

    if selected_category_id and selected_category_id.isdigit():
        selected_category_id = int(selected_category_id)
        products = products.filter(category_id=selected_category_id)
    else:
        selected_category_id = None


    categories = Category.objects.all()

    context = {
        "products": products,
        "categories": categories,
        "selected_category_id": selected_category_id,
    }

    return render(request, 'menu/menu_list.html', context)