# reliability

The goal: failures are rare, visible within minutes, and easy to undo.

## Checks and how to prove them

| Item | How to find problems | Proof the fix works |
|---|---|---|
| Timeouts | HTTP, database, Redis and queue clients created without a timeout | Each client sets one; a test against a hanging stub fails fast |
| Retries | Loops that retry instantly or forever | Exponential backoff with jitter and a cap; only timeouts, 429 and 5xx are retried, and `Retry-After` is obeyed; non-idempotent writes are not retried blindly |
| Structured logs | `console.log` or print strings in request paths | JSON lines with level, time, request id, route, status, duration |
| Log safety | Logged request bodies, headers, tokens | Passwords, tokens, cards and personal data are redacted |
| Tracing | No OpenTelemetry setup | Traces for incoming requests, database and outbound HTTP; exporter set by `OTEL_EXPORTER_OTLP_ENDPOINT`; trace id in logs |
| Latency metrics | No per-route timing | Duration histogram per route; the query or dashboard for P95 is in the report |
| Health checks | No `/healthz` or `/readyz` | Liveness says the process runs; readiness checks the database and cache |
| Uptime monitoring | Users report outages first | An outside monitor checks the site and one key endpoint every minute or so; a test outage on staging sends an alert to a real person |
| Dead letter queue | Failed jobs vanish or retry forever | A job that always fails lands in the dead letter queue after its last retry, raises an alert, and can be replayed once fixed |
| Graceful shutdown | Process exits on SIGTERM mid-request | In-flight requests finish within a deadline; new ones are refused; workers finish or requeue their job; database connections close |
| Integration tests | Only unit tests, or none | Main flows (sign up, core action, pay) run against a real test database in CI |
| Migrations | Schema changed by hand; no migration files | Every change is a numbered file in git; a fresh database builds from them; each has a tested down step, or a written forward fix when data can't be restored |
| Backups | No schedule, or never restored | Scheduled backups with retention, kept apart from the database; one restore done and written down with timings, then repeated on a schedule (for example quarterly) |
| Error tracking | Errors only in server logs; no frontend capture | A thrown test error shows up in the tracker with release, stack trace mapped to source, and no personal data; an alert fires on a new error |
| Graceful errors | No error boundary per route or major widget; blank screens on a render error; raw error text shown to users | A forced frontend error shows the error boundary fallback; a forced 500 shows a friendly message with a next step; details are in logs only |
| Feature flags | Risky features with no off switch | Turning the flag off hides the feature without a redeploy; both states are tested |

## Notes

- **Alerting:** a metric no one watches is not monitoring. Suggest alerts on
  error rate, P95 latency and failed jobs, and ask where they should go.
- **Error tracking:** Sentry and similar are hosted services: ask first. Upload
  releases and source maps so errors point at real code.
- **Feature flags:** start with config or a database table. Remove a flag once
  its feature is fully on, so flags don't pile up.
- **Health checks:** an endpoint nobody probes does nothing. Point the host's
  health check or an uptime monitor at it.
