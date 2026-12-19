from backend.dependencies import analyze_dependencies


def test_all_services_healthy():
    services = [
        {"id": 1, "name": "Payment Service",
         "status": "healthy"},

        {"id": 2, "name": "Authentication Service",
         "status": "healthy"},

        {"id": 3, "name": "Order Service",
         "status": "healthy"}
    ]

    results = analyze_dependencies(services)

    for service in results:
        assert service["dependency_status"] == "normal"
        assert service["failed_dependencies"] == []
def test_direct_dependency_failure():
    services = [
        {"id": 1, "name": "Payment Service",
         "status": "unhealthy"},
        {"id": 2, "name": "Authentication Service",
         "status": "healthy"},
        {"id": 3, "name": "Order Service",
         "status": "healthy"}
    ]

    results = analyze_dependencies(services)

    assert results[2]["dependency_status"] == "affected"
    assert results[2]["failed_dependencies"] == ["Payment Service"]
def test_cascading_failure():
    services = [
        {"id": 1, "name": "Payment Service",
         "status": "unhealthy"},
        {"id": 2, "name": "Authentication Service",
         "status": "healthy"},
        {"id": 3, "name": "Order Service",
         "status": "healthy"},
        {"id": 4, "name": "Inventory Service",
         "status": "healthy"},
        {"id": 5, "name": "Shipping Service",
         "status": "healthy"}
    ]

    results = analyze_dependencies(services)

    assert results[4]["dependency_status"] == "affected"
    assert "Payment Service" in results[4]["failed_dependencies"]
def test_multiple_failures():
    services = [
        {"id": 1, "name": "Payment Service",
         "status": "unhealthy"},
        {"id": 2, "name": "Authentication Service",
         "status": "unhealthy"},
        {"id": 3, "name": "Order Service",
         "status": "healthy"}
    ]

    results = analyze_dependencies(services)

    assert results[2]["dependency_status"] == "affected"
    assert len(results[2]["failed_dependencies"]) == 2
def test_empty_services():
    assert analyze_dependencies([]) == []
def test_circular_dependency(monkeypatch):
    from backend.dependencies import dependencies

    monkeypatch.setitem(dependencies, 1, [2])
    monkeypatch.setitem(dependencies, 2, [1])

    services = [
        {"id": 1, "name": "Payment Service",
         "status": "healthy"},
        {"id": 2, "name": "Authentication Service",
         "status": "healthy"}
    ]

    results = analyze_dependencies(services)

    assert len(results) == 2
    assert results[0]["dependency_status"] == "normal"
    assert results[1]["dependency_status"] == "normal"
def test_missing_dependency():
    services = [
        {
            "id": 3,
            "name": "Order Service",
            "status": "healthy"
        }
    ]

    results = analyze_dependencies(services)

    assert len(results) == 1
    assert results[0]["dependency_status"] == "normal"
    assert results[0]["failed_dependencies"] == []


def test_unhealthy_cycle_does_not_report_self(monkeypatch):
    from backend.dependencies import dependencies

    monkeypatch.setitem(dependencies, 1, [2])
    monkeypatch.setitem(dependencies, 2, [1])
    services = [
        {"id": 1, "name": "A", "status": "unhealthy"},
        {"id": 2, "name": "B", "status": "unhealthy"},
    ]
    results = analyze_dependencies(services)
    assert results[0]["failed_dependencies"] == ["B"]
    assert results[1]["failed_dependencies"] == ["A"]
