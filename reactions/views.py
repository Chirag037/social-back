# pyrefly: ignore [missing-import]
from rest_framework.views import APIView

# pyrefly: ignore [missing-import]
from rest_framework.response import Response

# pyrefly: ignore [missing-import]
from rest_framework import permissions

from .models import Reaction
from posts.models import Post


from .serializers import ReactionResponseSerializer


class ToggleLikeView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, post_id):
        user = request.user

        try:
            post = Post.objects.get(id=post_id)
        except Post.DoesNotExist:
            return Response({"error": "Post not found"}, status=404)

        reaction = Reaction.objects.filter(user=user, post=post)

        if reaction.exists():
            reaction.delete()
            return Response({"message": "Unliked"})

        new_reaction = Reaction.objects.create(user=user, post=post)
        serializer = ReactionResponseSerializer(new_reaction)
        return Response(serializer.data, status=201)
