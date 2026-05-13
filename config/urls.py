# # pyrefly: ignore [missing-import]
# from django.contrib import admin

# # pyrefly: ignore [missing-import]
# from django.urls import path, include

# # pyrefly: ignore [missing-import]
# from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

# urlpatterns = [
#     path("admin/", admin.site.urls),
#     # JWT AUth
#     path("api/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
#     path("api/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
#     # User registration
#     path("api/", include("users.urls")),
# ]
# pyrefly: ignore [missing-import]
from config import settings

# pyrefly: ignore [missing-import]
from django.contrib import admin

# pyrefly: ignore [missing-import]
from django.urls import path, include

# pyrefly: ignore [missing-import]
from django.conf.urls.static import static

# pyrefly: ignore [missing-import]
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    path("admin/", admin.site.urls),
    # auth
    path("api/token/", TokenObtainPairView.as_view()),
    path("api/token/refresh/", TokenRefreshView.as_view()),
    # apps
    path("api/", include("users.urls")),
    path("api/posts/", include("posts.urls")),
    path("api/comments/", include("comments.urls")),
    path("api/reactions/", include("reactions.urls")),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
