from django import forms
from .models import Shop, Products


class ShopForm(forms.ModelForm):
    class Meta:
        model = Shop
        fields = [
            'name', 'description', 'logo'
        ]


class ProductForm(forms.ModelForm):
    class Meta:
        model = Products
        fields = [
            'name', 'description', 'price', 'image', 'category', 'stock'
        ]

