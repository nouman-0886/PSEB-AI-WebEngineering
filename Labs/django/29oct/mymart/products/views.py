from django.shortcuts import render, get_object_or_404, redirect
from .models import Products , Shop# <-- Agar models.py mein class 'Products' hai toh 's' lagayein


from django.contrib.auth.decorators import login_required
from .forms import ShopForm, ProductForm 

def products(request):
    products = Products.objects.all()
    return render(request, 'products.html', {'products': products})

def product_detail(request, pk):
    product = get_object_or_404(Products, pk=pk)
    return render(request, 'product_detail.html', {'product': product})

@login_required 
def create_shop(request):
    if request.method == "POST":
        form = ShopForm(request.post, request.FILES)
        if form.is_valid():
            shop = form.save(commit=False)
            shop.owner = request.user
            shop.save()
            return redirect('add_product')
    else:
        form = ShopForm()
    return render(request, 'create_shop.html', { 'form' : form})


@login_required
def add_product(request):
    if not hasattr(request, 'shop'):
        return redirect('create_shop')

    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save(commit=False)
            product.shop = request.user.shop
            product.save()
            return redirect('products')
    else:
        form = ProductForm()
    return render(render, 'add_product.html', { 'form' : form})



def shop_list(request):
    shops = Shop.objects.all()
    return render(request, 'shop.html', {'shops': shops})

def shop_detail(request, pk):
    shop = get_object_or_404(Products, pk=pk)
    products = Products.objects.all()
    return render(request, 'shop_detail.html', {'shop': shop})