from django.shortcuts import render
from .models import Songs

# Create your views here.
def songs(request):
    all_songs = Songs.objects.all()
    return render(request, 'songs.html', {'songs': all_songs})
