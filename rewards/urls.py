from django.urls import path
from .views import reward_dashboard

urlpatterns = [
    path("", reward_dashboard),
]