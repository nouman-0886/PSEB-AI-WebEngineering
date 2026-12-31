from django.db import models
from django.contrib.auth.models import User

class Shop(models.Model):
    # owner = models.OneToOneField(User, on_delete=models.CASCADE, related_name='shop')
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='shop')
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    logo = models.ImageField(upload_to='shops/', blank=True, null=True)

    def __str__(self):
        return self.name


class Products(models.Model):
    shop = models.ForeignKey(Shop, on_delete=models.CASCADE, related_name='product', blank=True, null=True)
    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    image = models.ImageField(upload_to='product/', blank=True)
    category = models.CharField(max_length=100, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
