# pyrefly: ignore [missing-import]
from django.urls import path

# pyrefly: ignore [missing-import]
from .views import CommentListCreateView

urlpatterns = [
    path('', CommentListCreateView.as_view(), name='comments'),
]
