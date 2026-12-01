
from decimal import Decimal, InvalidOperation

from django.shortcuts import render

from .models import Product


def product_list(request):
    products = Product.objects.all()

    search_query = request.GET.get('search', '').strip()
    category = request.GET.get('category', '').strip()
    min_price = request.GET.get('min_price', '').strip()
    max_price = request.GET.get('max_price', '').strip()
    sort = request.GET.get('sort', '').strip()

    # Search products by name
    if search_query:
        products = products.filter(name__icontains=search_query)

    # Filter by category
    valid_categories = [choice[0] for choice in Product.CATEGORY_CHOICES]

    if category in valid_categories:
        products = products.filter(category=category)
    else:
        category = ''

    # Minimum price validation
    if min_price:
        try:
            min_value = Decimal(min_price)
            if min_value >= 0:
                products = products.filter(price__gte=min_value)
        except InvalidOperation:
            min_price = ''

    # Maximum price validation
    if max_price:
        try:
            max_value = Decimal(max_price)
            if max_value >= 0:
                products = products.filter(price__lte=max_value)
        except InvalidOperation:
            max_price = ''

    # Sorting
    if sort == 'price_low':
        products = products.order_by('price')

    elif sort == 'price_high':
        products = products.order_by('-price')

    elif sort == 'rating':
        products = products.order_by('-rating')

    else:
        products = products.order_by('-created_at')

    context = {
        'products': products,
        'search_query': search_query,
        'selected_category': category,
        'min_price': min_price,
        'max_price': max_price,
        'selected_sort': sort,
        'category_choices': Product.CATEGORY_CHOICES,
    }

    return render(request, 'products/home.html', context)
