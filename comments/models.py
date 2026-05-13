# pyrefly: ignore [missing-import]
from django.db import models

# pyrefly: ignore [missing-import]
from django.contrib.auth.models import User

# pyrefly: ignore [missing-import]
from posts.models import Post


class Comment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="comments")
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="comments")
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.text[:30]
