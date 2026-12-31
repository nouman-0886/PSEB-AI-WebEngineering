from django.contrib import admin
from . models import Products, Shop
from django.utils.html import format_html

# Register your models here.


admin.site.register(Shop)
@admin.register(Products)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'description', 'price', 'created_at')
    search_fields = ('name',)
    list_filter = ('created_at',)
    ordering = ('-created_at',)


    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="width: 80px; height: auto; border-redius: 6px;">',
                obj.image.url
            )
        return "No Preview Availabe"
    image_preview.short_descrption = "Preview"

