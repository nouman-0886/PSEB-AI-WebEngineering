from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Products, Shop
from .forms import ShopForm, ProductForm


def products(request):
    products = Products.objects.all()
    return render(request, 'products.html', {'products': products})


def product_detail(request, pk):
    product = get_object_or_404(Products, pk=pk)
    return render(request, 'product_detail.html', {'product': product})


@login_required
def create_shop(request):
    
    if hasattr(request.user, 'shop'):
     return redirect('add_product')
    
    if request.method == "POST":
        form = ShopForm(request.POST, request.FILES)
        if form.is_valid():
            shop = form.save(commit=False)
            shop.owner = request.user
            shop.save()
            return redirect('add_product')
    else:
        form = ShopForm()
    return render(request, 'create_shop.html', {'form': form})


@login_required
def add_product(request):
    if not request.user.shops.exists():
        return redirect('create_shop')

    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('products')
    else:
        form = ProductForm()
    
    # Dropdown mein sirf current user ki apni shops show karein
    form.fields['shop'].queryset = request.user.shops.all()
    return render(request, 'add_product.html', {'form': form})



def shop_list(request):
    shops = Shop.objects.all()
    return render(request, 'shops.html', {'shops': shops})


def shop_detail(request, pk):
    shop = get_object_or_404(Shop, pk=pk)
    products = Shop.objects.filter(shop=shop)
    return render(request, 'shop_detail.html', {'shop': shop, 'products': products})
