# pyrefly: ignore [missing-import]
from rest_framework import serializers
from .models import Reaction


class ReactionRequestSerializer(serializers.Serializer):
    post_id = serializers.IntegerField()


class ReactionResponseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reaction
        fields = ["id", "post", "user", "created_at"]
