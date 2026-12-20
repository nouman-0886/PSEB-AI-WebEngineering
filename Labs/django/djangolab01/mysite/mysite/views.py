from django.http import HttpResponse
from django.shortcuts import render
from courses.models import Course

def home(request):
    return render(request, 'index.html')



    # # courses = [
    # #     {"name": "Python Basics", "weeks": 4, "fee": 5000},
    # #     {"name": "Django Web Development", "weeks": 8, "fee": 0},
    # #     {"name": "React Frontend", "weeks": 6, "fee": 7500},
    # # ]
    # def courses(request):
    #     course_list = Course.objects.filter(is_active=True)
    #     context = {"city": "bahawalpur", "courses": course_list}
    #     return render(request, "courses.html", context)




def courses(request):
    course_list = Course.objects.all()
    context = {"city": "bahawalpur", "courses": course_list}
    return render(request, "courses.html", context)

def about(request):
    return HttpResponse("This is the About page")


def contact(request):
    return HttpResponse("Contact us at info@rohiacademy.pk")