from django.urls import path
from . import views


urlpatterns = [
    path('hello/', views.hello_api),
    path('students/', views.students_list),
    path('students/<int:pk>/', views.students_detail)
]
