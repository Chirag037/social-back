# pyrefly: ignore [missing-import]
from rest_framework.views import APIView

# pyrefly: ignore [missing-import]
from rest_framework.response import Response

# pyrefly: ignore [missing-import]
from rest_framework import status

# pyrefly: ignore [missing-import]
from rest_framework_simplejwt.tokens import RefreshToken

# pyrefly: ignore [missing-import]
from django.contrib.auth import authenticate


from .serializers import (
    UserRegistrationRequestSerializer,
    UserResponseSerializer,
    LoginRequestSerializer,
    LoginResponseSerializer,
)


class RegisterView(APIView):
    def post(self, request):
        serializer = UserRegistrationRequestSerializer(data=request.data)

        if serializer.is_valid():
            user = serializer.save()
            response_serializer = UserResponseSerializer(user)
            return Response(response_serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class LoginView(APIView):
    def post(self, request):
        serializer = LoginRequestSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        username = serializer.validated_data.get("username")
        password = serializer.validated_data.get("password")

        user = authenticate(username=username, password=password)

        if user is None:
            return Response(
                {"error": "Invalid Credentials"}, status=status.HTTP_401_UNAUTHORIZED
            )

        refresh = RefreshToken.for_user(user)
        access_token = str(refresh.access_token)
        refresh_token = str(refresh)
        user_serializer = LoginResponseSerializer(user)

        res = Response(
            {
                "message": "Login successful",
                "user": user_serializer.data,
                "access": access_token,
                "refresh": refresh_token,
            },
            status=status.HTTP_200_OK,
        )

        res.set_cookie("access_token", access_token, httponly=True)
        res.set_cookie("refresh_token", refresh_token, httponly=True)

        return res
