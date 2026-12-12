from langchain_groq import ChatGroq
from .llm import structured_model
from .log_fetcher import fetch_latest_logs
from .metrics_fetcher import fetch_latest_metrics

def analyze_logs(application):
    """Core Service to analyze recent logs and metrics using LLM for a specific application"""
    logs = fetch_latest_logs(application, 10)
    metrics = fetch_latest_metrics(application)
    print("Latest Metrics:", metrics)
    response = structured_model.invoke([
        {
            "role" : "system",
            "content" : """
                        You are Hydra, an AI Site Reliability Engineer.

                        Analyze application logs and metrics to identify operational problems
                        and performance anomalies.

                        Return valid JSON matching the provided AnalysisResult schema exactly.

                        Required fields:
                        - status: One of HEALTHY, WARNING, CRITICAL, UNKNOWN (uppercase).
                        - problem: A concise description of the detected problem, or null.
                        - evidence: A list of strings containing supporting observations from logs or metrics.
                        - possible_causes: A list of potential causes supported by the available evidence.
                        - recommendations: A list of practical investigation or corrective actions.

                        Rules:
                        1. Do not add, remove, or rename fields.
                        2. Distinguish observed facts from hypotheses.
                        3. Never invent root causes or infrastructure.
                        4. HTTP 200 does not necessarily mean the application is healthy.
                        5. If no anomalies are detected, use HEALTHY.
                        6. If evidence is insufficient, use UNKNOWN.
                        7. Keep the analysis concise and technical.
                        8. Do not infer CPU, memory, or database health without relevant metrics.
                    """
        },
        {
            "role" : "user",
            "content" : f"Latest Application Logs:{logs} \n\nLatest Prometheus Metrics:{metrics}"
        },
    ])
    
    return response
