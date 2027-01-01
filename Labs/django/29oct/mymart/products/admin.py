from django.contrib import admin
from .models import Products, Shop

@admin.register(Products)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'shop', 'category', 'price', 'stock', 'created_at']
    list_filter = ['category', 'created_at']
    ordering = ['-created_at']

@admin.register(Shop)
class ShopAdmin(admin.ModelAdmin):
    list_display = ['name', 'owner']
