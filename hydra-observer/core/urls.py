from .views import analyze, all_applications, single_application
from django.urls import path

urlpatterns = [
    path("analyze/<int:application_id>", analyze, name="analyze"),
    path("application", all_applications, name="applications"),
    path("application/<int:application_id>", single_application, name="single-application")
]