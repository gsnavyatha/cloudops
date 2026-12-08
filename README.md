# cloudops
Cloud-native service reliability and incident management platform for microservice monitoring, automated health checks, and performance analytics.

## Architecture

- FastAPI exposes service status, aggregate metrics, dependency analysis, incident history and latency history.
- A background monitor polls ten configured service health endpoints and records observations in PostgreSQL.
- The React dashboard consumes the backend API.

## Backend API

| GET endpoint | Purpose |
| --- | --- |
| `/health` | Backend liveness |
| `/services` | Current monitored service states |
| `/services/{service_id}` | Individual service state; returns 404 for unknown IDs |
| `/metrics` | Service counts, health percentage and mean latency |
| `/dependencies` | Direct and transitive failed dependencies; refreshes service checks |
| `/latency-history` | Per-minute mean healthy-response latency over the last 30 minutes |
| `/incidents` | Incident history |

## Monitoring behavior and limitations

Each HTTP health check uses a five-second HTTPX timeout setting. Checks are sequential, and the background loop waits ten seconds after each recording cycle before starting the next. Consequently, the polling interval is not a guaranteed failure-detection deadline. The backend liveness endpoint does not verify database connectivity or downstream readiness.

Service URLs can be overridden with environment variables `SERVICE_1_URL` through `SERVICE_10_URL`. PostgreSQL connectivity is configured through `DATABASE_URL`. Keep real credentials out of source control.
