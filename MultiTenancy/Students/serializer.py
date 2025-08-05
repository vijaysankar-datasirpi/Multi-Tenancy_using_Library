from .models import students
from rest_framework import serializers

class StudSerializer(serializers.ModelSerializer):
    class Meta:
        model=students
        fields='__all__'