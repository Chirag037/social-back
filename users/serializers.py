# pyrefly: ignore [missing-import]
from django.contrib.auth.models import User

# pyrefly: ignore [missing-import]
from rest_framework import serializers


class UserRegistrationRequestSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ["username", "password"]

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data["username"], password=validated_data["password"]
        )
        return user


class UserResponseSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username"]


class LoginRequestSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField()


class LoginResponseSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username"]

