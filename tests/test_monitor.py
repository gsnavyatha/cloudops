import sys
from pathlib import Path
from unittest.mock import patch, Mock
import httpx

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "backend")
)

from monitor import check_service


def create_service():
    return {
        "id": 1,
        "name": "Payment Service",
        "url": "http://127.0.0.1:8001/health",
        "status": "unknown",
        "latency_ms": 0
    }


def test_healthy_service():
    service = create_service()

    with patch("monitor.httpx.get") as mock_get:
        mock_get.return_value = Mock(
            status_code=200,
            json=lambda: {"status": "healthy"}
        )

        result = check_service(service)

    assert result["status"] == "healthy"
    assert result["latency_ms"] >= 0


def test_unhealthy_service():
    service = create_service()

    with patch("monitor.httpx.get") as mock_get:
        mock_get.return_value = Mock(
            status_code=200,
            json=lambda: {"status": "unhealthy"}
        )

        result = check_service(service)

    assert result["status"] == "unhealthy"


def test_http_error():
    service = create_service()

    with patch("monitor.httpx.get") as mock_get:
        mock_get.return_value = Mock(status_code=500)

        result = check_service(service)

    assert result["status"] == "unhealthy"


def test_connection_failure():
    service = create_service()

    with patch("monitor.httpx.get") as mock_get:
        mock_get.side_effect = httpx.ConnectError(
            "Connection failed"
        )

        result = check_service(service)

    assert result["status"] == "unhealthy"


def test_request_timeout():
    service = create_service()

    with patch("monitor.httpx.get") as mock_get:
        mock_get.side_effect = httpx.ReadTimeout(
            "Request timed out"
        )

        result = check_service(service)

    assert result["status"] == "unhealthy"


def test_invalid_json():
    service = create_service()

    with patch("monitor.httpx.get") as mock_get:
        mock_get.return_value.status_code = 200
        mock_get.return_value.json.side_effect = ValueError(
            "Invalid JSON"
        )

        result = check_service(service)

    assert result["status"] == "unhealthy"


def test_missing_status():
    service = create_service()

    with patch("monitor.httpx.get") as mock_get:
        mock_get.return_value = Mock(
            status_code=200,
            json=lambda: {}
        )

        result = check_service(service)

    assert result["status"] == "unhealthy"


def test_latency_calculation():
    service = create_service()

    with patch("monitor.httpx.get") as mock_get:
        mock_get.return_value = Mock(
            status_code=200,
            json=lambda: {"status": "healthy"}
        )

        with patch("monitor.time.perf_counter",
                   side_effect=[1.0, 1.25]):

            result = check_service(service)

    assert result["latency_ms"] == 250.0
from monitor import check_all_services, record_health_checks
import psycopg


def test_check_all_services():
    services = [create_service(), create_service()]

    with patch("monitor.services", services):
        with patch("monitor.check_service") as mock_check:
            result = check_all_services()

    assert len(result) == 2
    assert mock_check.call_count == 2


def test_record_health_checks():
    service = create_service()

    with patch("monitor.check_all_services",
               return_value=[service]):
        with patch("monitor.save_health_check") as mock_save:
            with patch("monitor.update_incident") as mock_update:
                record_health_checks()

    mock_save.assert_called_once_with(service)
    mock_update.assert_called_once_with(service)


def test_database_error():
    service = create_service()

    with patch("monitor.check_all_services",
               return_value=[service]):
        with patch("monitor.save_health_check") as mock_save:
            with patch("monitor.update_incident") as mock_update:
                mock_save.side_effect = psycopg.Error(
                    "Database unavailable"
                )

                record_health_checks()

    mock_save.assert_called_once_with(service)
    mock_update.assert_not_called()
import asyncio
from unittest.mock import AsyncMock
from monitor import monitor_services


def test_background_monitoring():
    with patch("monitor.asyncio.to_thread",
               new_callable=AsyncMock) as mock_thread:

        with patch("monitor.asyncio.sleep",
                   new_callable=AsyncMock) as mock_sleep:

            mock_sleep.side_effect = asyncio.CancelledError

            try:
                asyncio.run(monitor_services())

            except asyncio.CancelledError:
                pass

    mock_thread.assert_awaited_once_with(record_health_checks)
    mock_sleep.assert_awaited_once_with(10)


def test_malformed_health_payloads():
    for payload in (None, [], "healthy", {"status": None},
                    {"status": "unexpected"}, {"status": []}):
        service = create_service()
        with patch("monitor.httpx.get") as mock_get:
            mock_get.return_value = Mock(status_code=200)
            mock_get.return_value.json.return_value = payload
            result = check_service(service)
        assert result["status"] == "unhealthy"
        assert result["latency_ms"] >= 0
