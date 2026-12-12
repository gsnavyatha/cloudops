import sys
from pathlib import Path
from unittest.mock import patch

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "backend")
)

from metrics import calculate_metrics


def test_all_services_healthy():
    services = [
        {"status": "healthy", "latency_ms": 20},
        {"status": "healthy", "latency_ms": 40}
    ]

    with patch("metrics.services", services):
        result = calculate_metrics()

    assert result["total_services"] == 2
    assert result["healthy_services"] == 2
    assert result["unhealthy_services"] == 0
    assert result["average_latency_ms"] == 30
    assert result["health_percentage"] == 100


def test_all_services_unhealthy():
    services = [
        {"status": "unhealthy", "latency_ms": 100},
        {"status": "unhealthy", "latency_ms": 200}
    ]

    with patch("metrics.services", services):
        result = calculate_metrics()

    assert result["total_services"] == 2
    assert result["healthy_services"] == 0
    assert result["unhealthy_services"] == 2
    assert result["average_latency_ms"] == 150
    assert result["health_percentage"] == 0


def test_mixed_services():
    services = [
        {"status": "healthy", "latency_ms": 20},
        {"status": "healthy", "latency_ms": 40},
        {"status": "unhealthy", "latency_ms": 100}
    ]

    with patch("metrics.services", services):
        result = calculate_metrics()

    assert result["total_services"] == 3
    assert result["healthy_services"] == 2
    assert result["unhealthy_services"] == 1
    assert result["average_latency_ms"] == 53.33
    assert result["health_percentage"] == 66.67


def test_empty_services():
    with patch("metrics.services", []):
        result = calculate_metrics()

    assert result["total_services"] == 0
    assert result["healthy_services"] == 0
    assert result["unhealthy_services"] == 0
    assert result["average_latency_ms"] == 0
    assert result["health_percentage"] == 0


def test_zero_latency():
    services = [
        {"status": "healthy", "latency_ms": 0}
    ]

    with patch("metrics.services", services):
        result = calculate_metrics()

    assert result["average_latency_ms"] == 0
    assert result["health_percentage"] == 100


def test_unknown_status_is_counted_as_unhealthy():
    # Before the first poll, unknown services must not inflate health.
    with patch("metrics.services", [
        {"status": "unknown", "latency_ms": 0},
        {"status": "healthy", "latency_ms": 10},
    ]):
        result = calculate_metrics()
    assert result == {
        "total_services": 2,
        "healthy_services": 1,
        "unhealthy_services": 1,
        "average_latency_ms": 5.0,
        "health_percentage": 50.0,
    }


def test_fractional_latency_rounding():
    with patch("metrics.services", [
        {"status": "healthy", "latency_ms": 1.01},
        {"status": "healthy", "latency_ms": 1.02},
        {"status": "unhealthy", "latency_ms": 1.02},
    ]):
        result = calculate_metrics()
    assert result["average_latency_ms"] == 1.02
    assert result["health_percentage"] == 66.67
