from django.db import models

# Create your models here.
class Songs(models.Model):
    song_name = models.CharField(max_length=200)
    singer = models.CharField(max_length=150)
    album = models.CharField(max_length=150)
    duration = models.CharField(max_length=10)
    genre = models.CharField(max_length=100)
    release_year = models.IntegerField()

    def __str__(self):
        return super().__str__()