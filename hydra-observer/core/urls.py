from .views import analyze
from django.urls import path

urlpatterns = [
    path("analyze", analyze, name="analyze")
]