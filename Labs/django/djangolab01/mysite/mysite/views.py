from django.http import HttpResponse
from django.shortcuts import render


def home(request):
    return render(request, 'index.html')


def courses(request):
    courses = [
        {"name": "Python Basics", "weeks": 4, "fee": 5000},
        {"name": "Django Web Development", "weeks": 8, "fee": 0},
        {"name": "React Frontend", "weeks": 6, "fee": 7500},
    ]
    context = {"city": "bahawalpur", "courses": courses}
    return render(request, 'courses.html',context)

def about(request):
    return HttpResponse("This is the About page")


def contact(request):
    return HttpResponse("Contact us at info@rohiacademy.pk")