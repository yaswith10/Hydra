from django.shortcuts import render
from core.models import Application

# Create your views here.

def dashboard(request):
    applications = Application.objects.all()

    return render(request, "dashboard/index.html", {
        "applications" : applications
    })
