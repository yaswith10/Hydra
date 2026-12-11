from rest_framework.decorators import api_view
from rest_framework.response import Response

from .service.ai.llm_analyzer import analyze_logs

# Create your views here.

@api_view(["GET"])
def analyze(request, id: int):
    
    response = analyze_logs()
    return Response(response.model_dump())

@api_view(["PUT"])
def modify_config(reqeust):
    pass

