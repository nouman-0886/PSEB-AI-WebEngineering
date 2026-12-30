from django.shortcuts import render, get_object_or_404
from .models import Products  # <-- Agar models.py mein class 'Products' hai toh 's' lagayein

def products(request):
    products = Products.objects.all()
    return render(request, 'products.html', {'products': products})

def product_detail(request, pk):
    product = get_object_or_404(Products, pk=pk)
    return render(request, 'product_detail.html', {'product': product})
