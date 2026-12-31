from django import forms
from . models import Shop, Product


class ShopForm(forms.ModelForm):
    class Meta:
        model = Shop
        feilds = [
            'name', 'description', 'logo'
        ]


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        feilds = [
            'name', 'description', 'price', 'image', 'category', 'stock'
        ]
