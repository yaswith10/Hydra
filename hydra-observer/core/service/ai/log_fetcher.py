import subprocess

def fetch_latest_logs(lines=10, docker_container_name="reference-ecommerce-order-service-1"):
    """Fetches the Latest Logs from a running Docker Container"""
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