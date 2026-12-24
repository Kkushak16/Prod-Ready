# reliability

The goal: failures are rare, visible within minutes, and easy to undo.

## Checks and how to prove them

| Item | How to find problems | Proof the fix works |
|---|---|---|
| Timeouts | HTTP, database, Redis and queue clients created without a timeout | Each client sets one; a test against a hanging stub fails fast |
| Retries | Loops that retry instantly or forever | Backoff with jitter and a cap; non-idempotent writes are not retried blindly |
| Structured logs | `console.log` or print strings in request paths | JSON lines with level, time, request id, route, status, duration |
| Log safety | Logged request bodies, headers, tokens | Passwords, tokens, cards and personal data are redacted |
| Tracing | No OpenTelemetry setup | Traces for incoming requests, database and outbound HTTP; exporter set by `OTEL_EXPORTER_OTLP_ENDPOINT`; trace id in logs |
| Latency metrics | No per-route timing | Duration histogram per route; the query or dashboard for P95 is in the report |
| Health checks | No `/healthz` or `/readyz` | Liveness says the process runs; readiness checks the database and cache |
| Graceful shutdown | Process exits on SIGTERM mid-request | In-flight requests finish; new ones are refused |
| Integration tests | Only unit tests, or none | Main flows (sign up, core action, pay) run against a real test database in CI |
| Backups | No schedule, or never restored | Scheduled backups with retention; one restore done and written down with timings |
| Rollback | Deploys with no health gate | Failed health check returns traffic to the last release automatically |

## Notes

- **Alerting:** a metric no one watches is not monitoring. Suggest alerts on
  error rate, P95 latency and failed jobs, and ask where they should go.
- **Error tracking:** if the project uses Sentry or similar, make sure releases
  and source maps are uploaded so errors point at real code.
- **Feature flags:** risky changes can ship behind a flag, so turning one off
  beats a redeploy.
