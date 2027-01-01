from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Contact
from products.models import Products, Shop

def home(request):
    products = Products.objects.order_by('-created_at')[:8]
    shop = Shop.objects.first()
    featured = Products.objects.exclude(image='').order_by('-created_at').first()
    return render(request, 'home.html', {'products': products, 'shop': shop, 'featured': featured})

def about(request):
    return render(request, 'about.html')

def contact(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        Contact.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message
        )
        messages.success(request, "Your message has been sent successfully!")
        return redirect('contact')

    return render(request, 'contact.html')
