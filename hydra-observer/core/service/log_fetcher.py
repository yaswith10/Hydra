import subprocess

def fetch_latest_logs(lines=10):
    result = subprocess.run(
        [
            "docker", "logs",
            "--tail", str(lines),
            "reference-ecommerce-order-service-1"
        ],
        capture_output=True,
        text=True,
        timeout=10
    )

    if result.returncode != 0:
        raise RuntimeError(result.stderr)

    return result.stdout + result.stderr