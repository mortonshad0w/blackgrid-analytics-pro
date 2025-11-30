from rest_framework import serializers
from django.contrib.auth import aauthenticate
from .models import User

class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField()

    def validate(self, data):
        user = aauthenticate(username=data['username'], password=data['password'])
        if not user:
            raise serializers.ValidationError('Invalid Login')
        return User