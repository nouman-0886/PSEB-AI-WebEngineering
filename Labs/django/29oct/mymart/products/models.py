from django.db import models

# Create your models here.
class Products(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    image = models.ImageField(upload_to='product/', blank=True)
    category = models.CharField(max_length=100, blank=True)
    updated_at = models.DateTimeField(auto_now_add=True)
    # slug = models.SlugField(unique=True)


    def __str__(self):
        return self.name