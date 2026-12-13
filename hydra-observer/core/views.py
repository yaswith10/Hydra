from rest_framework.decorators import api_view
from rest_framework.response import Response

from django.shortcuts import get_object_or_404

from .service.ai.llm_analyzer import analyze_logs
from .models import Application

# Create your views here.

@api_view(["GET"])
def analyze(request, application_id: int):
    application = get_object_or_404(Application, id=application_id)
    response = analyze_logs(application=application)
    return Response(response.model_dump())

@api_view(["GET"])
def all_applications(request):
    applications = Application.objects.all()
    response_json = { "data" : [] }
    for application in applications:
        response_json["data"].append({
            "id" : application.id,
            "name" : application.name,
            "description" : application.description,
            "docker_container_name" : application.docker_container_name,
            "promethueus_url" : application.prometheus_url
        })
    
    return Response(response_json)

@api_view(["GET"])
def single_application(request, application_id):
    application = get_object_or_404(Application, application_id)
    response_json = {
        "data" : {
            "id" : application_id,
            "name" : application.name,
            "description" : application.description,
            "docker_container_name" : application.docker_container_name,
            "prometheus_url" : application.prometheus_url
        }
    }

    return Response(response_json)

