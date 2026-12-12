import subprocess

def fetch_latest_logs(application, lines=10):
    """Fetches the Latest Logs from a running Docker Container"""
    docker_container_name = application.docker_container_name
    if(docker_container_name == ""):
        return "Docker configuration is not set for this Application"
    result = subprocess.run(
        [
            "docker", "logs",
            "--tail", str(lines),
            docker_container_name
        ],
        capture_output=True,
        text=True,
        timeout=10
    )

    if result.returncode != 0:
        return f"Runtime Error: {result.stderr}"

    return result.stdout + result.stderr