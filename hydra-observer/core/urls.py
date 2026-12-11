from .views import analyze
from django.urls import path

urlpatterns = [
    path("analyze/<int:id>", analyze, name="analyze")
]