from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from .models import students
from .serializer import StudSerializer

class Students(ModelViewSet):
    queryset=students.objects.all()
    serializer_class=StudSerializer