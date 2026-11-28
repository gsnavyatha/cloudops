import os

service_names = [
    "Payment Service",
    "Authentication Service",
    "Order Service",
    "Inventory Service",
    "Shipping Service",
    "Notification Service",
    "User Service",
    "Analytics Service",
    "Product Service",
    "API Gateway"
]

services = []

for i, name in enumerate(service_names, start=1):
    services.append({
        "id": i,
        "name": name,
        "url": os.getenv(
            f"SERVICE_{i}_URL",
            f"http://127.0.0.1:{8000 + i}/health"
        ),
        "status": "unknown",
        "latency_ms": 0
    })