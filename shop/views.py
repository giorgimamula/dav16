from django.shortcuts import render
from .models import Product
from django.db.models import Q

def product_queries(request):
    products_1 = Product.objects.filter(Q(price__gt=50) | Q(quantity__lt=10))
    products_2 = Product.objects.filter(
        Q(name__icontains="phone") & Q(price__gte=100) & Q(price__lte=500)
    )
    products_3 = Product.objects.exclude(price__lt=200)

    context = {
        'products_1': products_1,
        'products_2': products_2,
        'products_3': products_3,
    }

    return render(request, 'shop/product_queries.html', context)
from django.shortcuts import render
from .models import Product
from django.db.models import F

def f_expressions_view(request):
    Product.objects.update(price=F('price') + 10)
    products_price_gt_quantity = Product.objects.filter(price__gt=F('quantity'))
    Product.objects.update(quantity=F('quantity') + 1)

    context = {
        'products_price_gt_quantity': products_price_gt_quantity,
    }

    return render(request, 'shop/f_expressions.html', context)
