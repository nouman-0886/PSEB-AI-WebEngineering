from rest_framework import serializers
from . models import Student

class StudentSerializers(serializers.ModelSerializer):
    class Meta:
        model = Student
        #in some cases we wanna get sepecific filds instead of whole dectionary
        # fields = ['id', 'name']
        fields = '__all__'
        