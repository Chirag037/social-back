# # pyrefly: ignore [missing-import]
# from django.urls import path
# from .views import ToggleLikeView

# urlpattern = [
#     path("posts/<int:post_id>/like/", ToggleLikeView.as_view(), name="toggle_like"),
# ]
# pyrefly: ignore [missing-import]
from django.urls import path
from .views import ToggleLikeView

urlpatterns = [
    path("posts/<int:post_id>/like/", ToggleLikeView.as_view()),
]
