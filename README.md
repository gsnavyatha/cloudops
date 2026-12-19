# CloudOps
**Cloud-Native Service Reliability Platform**

A containerized observability and incident management platform that monitors a simulated microservice environment, tracks service health and response times, and identifies downstream impact when dependencies fail.

**Python · FastAPI · PostgreSQL · React · TypeScript · Docker Compose · GitHub Actions**

| 10 monitored services | 8 REST endpoints | 90% CI coverage threshold |
| :---: | :---: | :---: |

## Engineering highlights

- **Service monitoring:** HTTP health checks with timeout handling, response-time measurement, and a background monitoring loop.
- **Dependency analysis:** Recursive graph traversal identifies direct and transitive failed dependencies, with cycle prevention.
- **Incident lifecycle:** PostgreSQL-backed incident records are opened on failure and resolved when a service recovers.
- **Telemetry storage:** Persistent health-check history and SQL aggregation of healthy-service latency over the last 30 minutes.
- **Full-stack observability:** React dashboard with service health, latency charts, incident history, and an interactive dependency graph.
- **Software quality:** Pytest coverage checks and automated frontend builds through GitHub Actions.

## Architecture

```mermaid
flowchart LR
    UI["React dashboard"] -->|REST API| API["FastAPI backend"]
    API --> Monitor["Background monitor"]
    Monitor -->|HTTP health checks| Services["10 simulated microservices"]
    Monitor -->|Persist telemetry and incidents| DB[("PostgreSQL")]
    API --> Graph["Dependency analysis"]
    API -->|Query history| DB
```

The background monitor records service health and incident changes, then waits 10 seconds before the next monitoring cycle. The dashboard refreshes service and incident data every five seconds. Dependency impact is determined from a defined service graph, while individual service health is measured through HTTP requests.

## Technology stack

| Layer | Technology |
|---|---|
| Backend | Python, FastAPI, Uvicorn, HTTPX |
| Data persistence | PostgreSQL, Psycopg, SQL |
| Frontend | React, TypeScript, Vite, Recharts, React Flow |
| Infrastructure | Docker, Docker Compose |
| Testing and CI | Pytest, pytest-cov, GitHub Actions |

## Getting started

**Prerequisite:** Docker with Docker Compose.

```bash
git clone https://github.com/gsnavyatha/cloudops.git
cd cloudops
```

Create a `.env` file in the project root with a local database password:

```dotenv
POSTGRES_PASSWORD=your_local_password
```

Start the platform:

```bash
docker compose up --build -d
```

- Dashboard: http://localhost:3000
- Interactive API documentation: http://localhost:8080/docs
- Backend health: http://localhost:8080/health

### Demonstrate failure and recovery

```bash
docker compose stop payment
# Observe the payment incident and affected dependencies in the dashboard.
docker compose start payment
# Observe recovery after the next monitoring cycle.
```

Stop the platform with `docker compose down`. The database volume is retained.

## REST API

| Endpoint (GET) | Purpose |
|---|---|
| `/` | API welcome response |
| `/health` | Backend health |
| `/services` | All monitored services |
| `/services/{service_id}` | Individual service details |
| `/metrics` | Aggregate health and latency metrics |
| `/dependencies` | Direct and transitive dependency impact |
| `/latency-history` | Last 30 minutes of healthy-service latency |
| `/incidents` | Incident history and resolution status |

## Repository structure

```text
cloudops/
├── backend/              # API, monitoring, metrics, dependency analysis
├── database/             # PostgreSQL initialization
├── frontend/             # React and TypeScript dashboard
├── microservices/        # Simulated service endpoints
├── tests/                # Automated backend tests
├── .github/workflows/    # Continuous integration
└── docker-compose.yml   # Multi-container environment
```

## Testing and continuous integration

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
python -m pytest tests/ --cov=backend --cov-report=term-missing --cov-fail-under=90
```

The [CI workflow](.github/workflows/ci.yml) runs backend tests with a 90% coverage threshold and builds the TypeScript frontend on pushes and pull requests to `main`.

## Scope and next steps

CloudOps is a local engineering demonstration using simulated microservices, not a production deployment. Potential extensions include concurrent health checks, external alerting, service-level objectives, and load testing.
