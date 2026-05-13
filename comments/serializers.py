# pyrefly: ignore [missing-import]
from rest_framework import serializers
from .models import Comment


class CommentRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ["text", "post"]


class CommentResponseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ["id", "text", "user", "post", "created_at"]
