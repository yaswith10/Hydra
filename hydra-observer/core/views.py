from rest_framework.decorators import api_view
from rest_framework.response import Response

from .service.llm_analyzer import analyze_logs

# Create your views here.

@api_view(["GET"])
def analyze(request):
    response = analyze_logs()
    return Response(response.model_dump())


