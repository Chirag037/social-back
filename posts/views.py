# pyrefly: ignore [missing-import]
from rest_framework.views import APIView

# pyrefly: ignore [missing-import]
from rest_framework.response import Response

# pyrefly: ignore [missing-import]
from rest_framework import status

# pyrefly: ignore [missing-import]
from rest_framework.permissions import (
    IsAuthenticated,
)

from .models import Post
from .serializers import PostRequestSerializer, PostResponseSerializer


class PostView(APIView):
    permission_classes = [IsAuthenticated]  # only logged-in users

    # GET ALL POSTS
    def get(self, request):
        posts = Post.objects.all().order_by("-created_at")
        serializer = PostResponseSerializer(posts, many=True)
        return Response(serializer.data)

    # CREATE POST
    def post(self, request):
        serializer = PostRequestSerializer(data=request.data)

        if serializer.is_valid():
            post = serializer.save(user=request.user)  # AUTO USER LINK
            response_serializer = PostResponseSerializer(post)
            return Response(response_serializer.data, status=201)

        return Response(serializer.errors, status=400)

    # delete post
    def delete(self, request, pk):
        post = Post.objects.get(pk=pk)
        if not post.user == request.user:
            return Response({"error": "you can only delete your own posts"}, status=403)
        post.delete()

        return Response(
            {"message": "post deleted successufully"}, status=status.HTTP_204_NO_CONTENT
        )
