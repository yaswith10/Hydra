import requests

def fetch_latest_metrics(metrics_url = "http://localhost:9090"):
    try:
        response = requests.get(metrics_url + "/api/v1/query?query=up", timeout=10)
        response.raise_for_status()
        return {
            "available" : True,
            "data" : response.json()
        }
    except requests.exceptions.RequestException as e:
        return {
            "available" : False,
            "error" : str(e)
        }
        

    