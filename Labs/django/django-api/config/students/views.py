from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Student
from . serializers import StudentSerializers
from rest_framework import status

# Create your views here.
@api_view(['GET'])
def hello_api(request):
    # data={
    #     'message' : "welcome to Dajngo APi",
    #     'by' : "Nouman"
    # }
    return Response({
        'message' : "welcome to Dajngo APi",
                'by' : "Nouman",
                'status' : "OK",
    })
    
    
@api_view(['GET', 'POST'])
def students_list(request):
    
    if request.method == "GET":
        students = Student.objects.all()
        serializer = StudentSerializers(
            students,
            many=True
        )      
        return Response(serializer.data)
    
    elif request.method == "POST":
        serializer = StudentSerializers( 
            data=request.data
        )
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )
            
@api_view(['GET', "PUT", "PATCH", "DELETE"])
def students_detail(request, pk):  
    
    student = get_object_or_404(Student, pk=pk)
    
    if request.method == "GET":
        serializer = StudentSerializers(student)
        return Response(serializer.data)
    
    elif request.method == "PUT":
        
        serializer = StudentSerializers(
            student,
            data = request.data
        )
        
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        
        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )
        
    elif request.method == "PATCH":
        serializer = StudentSerializers(
                    student,
                    data = request.data,
                    partial = True
                )
                
        if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
                
        return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
                )
    elif request.method == "DELETE":
        
        student.delete()
        return Response(
            {"message", "Deleted sucessfully"},
            status=status.HTTP_204_NO_CONTENT
        )
        
        
        
            
        
  
