import requests

def fetch_latest_metrics(application):
    prometheus_url = application.prometheus_url
    if(prometheus_url == None):
        return "Promethues is not configured in the Applciation"
    try:
        response = requests.get(prometheus_url + "/api/v1/query?query=up", timeout=10)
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
        

    