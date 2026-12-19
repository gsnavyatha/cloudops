"""Regression coverage for service discovery configuration (AI-agent authored)."""
import os
import runpy
from pathlib import Path
from unittest.mock import patch

SERVICE_MODULE = Path(__file__).resolve().parents[1] / "backend" / "services.py"


def load_services(environment):
    # Execute in an isolated namespace without changing the imported service list.
    with patch.dict(os.environ, environment, clear=True):
        return runpy.run_path(str(SERVICE_MODULE))["services"]


def test_default_service_configuration():
    services = load_services({})
    assert len(services) == 10
    assert [service["id"] for service in services] == list(range(1, 11))
    for service in services:
        assert service["url"] == f"http://127.0.0.1:{8000 + service['id']}/health"
        assert service["status"] == "unknown"
        assert service["latency_ms"] == 0


def test_service_url_override_is_isolated():
    services = load_services({"SERVICE_2_URL": "http://auth:8000/health"})
    assert services[1]["url"] == "http://auth:8000/health"
    for service in services:
        if service["id"] != 2:
            assert service["url"] == f"http://127.0.0.1:{8000 + service['id']}/health"
