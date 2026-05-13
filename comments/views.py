# pyrefly: ignore [missing-import]
from django.shortcuts import render

# pyrefly: ignore [missing-import]
from rest_framework import generics, permissions, status

# pyrefly: ignore [missing-import]
from rest_framework.response import Response

# pyrefly: ignore [missing-import]
from .models import Comment

# pyrefly: ignore [missing-import]
from .serializers import CommentRequestSerializer, CommentResponseSerializer


class CommentListCreateView(generics.ListCreateAPIView):
    queryset = Comment.objects.all()
    permission_classes = [permissions.IsAuthenticated]

    def get_serializer_class(self):
        if self.request.method == "POST":
            return CommentRequestSerializer
        return CommentResponseSerializer

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        comment = serializer.save(user=self.request.user)
        response_serializer = CommentResponseSerializer(comment)
        return Response(response_serializer.data, status=status.HTTP_201_CREATED)
