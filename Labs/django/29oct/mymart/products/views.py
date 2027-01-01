from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_POST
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
    # Agar user ki shop pehle se bani hai to dobara create nahi kar sakta
    if hasattr(request.user, 'shop'):
        return redirect('shop_detail', pk=request.user.shop.pk)

    # Website par sirf ek hi shop ho sakti hai
    if Shop.objects.exists():
        return redirect('home')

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
    # Agar user ki shop nahi bani to pehle shop create karwayein
    if not hasattr(request.user, 'shop'):
        return redirect('create_shop')

    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save(commit=False)
            product.shop = request.user.shop
            product.save()
            return redirect('shop_detail', pk=request.user.shop.pk)
    else:
        form = ProductForm()
    return render(request, 'add_product.html', {'form': form})

@login_required
@require_POST
def remove_product(request, pk):
    # Sirf shop ka owner apna product remove kar sakta hai
    product = get_object_or_404(Products, pk=pk, shop__owner=request.user)
    shop_pk = product.shop.pk
    name = product.name
    product.delete()
    messages.success(request, f'"{name}" removed from your shop.')
    return redirect('shop_detail', pk=shop_pk)

def shop_detail(request, pk):
    shop = get_object_or_404(Shop, pk=pk)
    products = Products.objects.filter(shop=shop).order_by('-created_at')
    return render(request, 'shop_detail.html', {'shop': shop, 'products': products, 'is_owner': shop.owner == request.user})
