from rest_framework import serializers  # pyrefly: ignore [missing-import]
from .models import Post  # pyrefly: ignore [missing-import]


class PostRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = ["content"]


class PostResponseSerializer(serializers.ModelSerializer):
    likes_count = serializers.SerializerMethodField()
    comments_count = serializers.SerializerMethodField()

    class Meta:
        model = Post
        fields = [
            "id",
            "user",
            "content",
            "created_at",
            "likes_count",
            "comments_count",
        ]

    def get_likes_count(self, obj):
        return obj.reactions.count()

    def get_comments_count(self, obj):
        return obj.comments.count()
