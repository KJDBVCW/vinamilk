from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from .views import AuthViewSet

urlpatterns = [
    path("register/", AuthViewSet.as_view({"post": "register"}), name="auth_register"),
    path("login/", AuthViewSet.as_view({"post": "login"}), name="auth_login"),
    path("logout/", AuthViewSet.as_view({"post": "logout"}), name="auth_logout"),
    path("token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
]
