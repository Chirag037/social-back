# pyrefly: ignore [missing-import]
from django.urls import path
from .views import PostView
from reactions.views import ToggleLikeView

urlpatterns = [
    path("", PostView.as_view()),
    path("<int:pk>/", PostView.as_view()),
    path("<int:pk>/like/", ToggleLikeView.as_view()),
]
