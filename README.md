# cloudops
Cloud-native service reliability and incident management platform for microservice monitoring, automated health checks, and performance analytics.

## Backend API reference

All routes below use GET. Paths are relative to the running FastAPI backend.

| Route | Purpose |
| --- | --- |
| `/` | Welcome message |
| `/health` | Backend health response; does not establish that downstream services or PostgreSQL are healthy |
| `/services` | Current in-memory service records |
| `/services/{service_id}` | One service record; returns HTTP 404 for an unknown ID |
| `/metrics` | Aggregate service health and latency |
| `/dependencies` | Checks services and analyzes failed dependencies; may perform outbound network requests |
| `/latency-history` | Stored latency history |
| `/incidents` | Stored incident records |

### Interpreting startup state

Service records start with status `unknown` and latency `0` before the first health check. A zero startup latency is not a measured response time. Do not interpret the backend's `/health` response as proof that all monitored services are available. Use `/services` and `/metrics` for downstream monitoring information.

The ten monitored service URLs can be configured with `SERVICE_1_URL` through `SERVICE_10_URL`. Without overrides, the backend uses loopback ports 8001 through 8010 and the `/health` path. In a container deployment, configure reachable service addresses rather than assuming loopback points to other containers.
