from django.db import models

# Create your models here.

from django.db import models


class Course(models.Model):
    name = models.CharField(max_length=100)
    weeks = models.PositiveIntegerField(default=4)
    fee = models.DecimalField(max_digits=8, decimal_places=0, default=0)
 
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
