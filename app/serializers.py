from rest_framework import serializers
from .models import Issue, UserRole
from django.http import JsonResponse

class IssueSerializer(serializers.ModelSerializer):
    class Meta:
        model = Issue
        fields = ['title', 'description', 'status', 'created_at', 'updated_at']
    def validate_title(self, value):
        if value=="":
            raise serializers.ValidationError("Title cannot be empty.")
        return value

class UserRoleSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserRole
        fields = ['username', 'role','password']
    def validate_role(self, value):
        if value not in ['admin', 'user']:
            raise serializers.ValidationError("Role must be either 'admin' or 'user'.")
        return value
    
        