from rest_framework import serializers
from .models import Content
from django.contrib.auth.models import User

class UserSerializer(serializers.ModelSerializer):
    role = serializers.CharField(source='userprofile.role.name')

    class Meta:
        model = User
        fields = ['id', 'username', 'role']
        read_only_fields = ['author']

class ContentSerializer(serializers.ModelSerializer):
    author = serializers.HiddenField(default=serializers.CurrentUserDefault())

    class Meta:
        model = Content
        fields = ['id', 'title', 'body', 'author', 'created_at']
        read_only_fields = ['created_at']