---
name: prodready
description: >-
  Production-hardening pass for a web app: performance (Redis caching, debouncing,
  lazy loading, image formats, pagination, N+1 queries, compression), UI/UX
  (skeletons, optimistic UI, layout stability, responsive, empty states,
  transitions), security (Argon2id, server-side secrets, RBAC, parameterized
  queries, rate limiting, cookies, input validation), scalability (stateless
  servers, queues, load balancing, circuit breakers, idempotency keys) and
  reliability (backups, structured logs, OpenTelemetry, timeouts, integration
  tests, rollbacks, P95 latency). Use when the user types /prodready or asks to
  make an app production-ready, harden it, or apply this checklist.
license: PolyForm-Noncommercial-1.0.0 (free for personal use; commercial use needs a paid licence)
---

# prodready: production-hardening checklist

Apply the checklist below to the app in the current workspace. Work only on what
the app actually has: a static site has no database, so N+1 queries and backups
do not apply. Mark those items "not applicable" with a reason and move on.
Do not invent infrastructure the app does not need.

## Process

1. **Survey first.** Before changing anything, read the code. Find the stack
   (frontend, backend, database, hosting, package manager), how the app is run,
   built and tested, and what already exists (caching, auth, logging, tests).
   Run the existing tests and build once, and note the baseline result.
2. **Plan.** Write a table: each checklist item, whether it applies, what exists
   now, and the planned change. Show it to the user before step 3.
3. **Ask before costly or risky steps.** Get a yes before you:
   - add a paid or hosted service (Redis host, queue, monitoring vendor, CDN),
   - change infrastructure or deploy config (load balancer, scaling, CI rollback),
   - run a database migration, or change how passwords or sessions are stored,
   - add a new dependency where the platform or an installed library would do.
4. **Implement in this order:** security, reliability, performance, UI/UX,
   scalability. Security first, because the other changes are wasted on an app
   that leaks data. Make small commits, one area at a time, only if the user
   asked you to commit.
5. **Verify every change** with the check named in each section. A change that
   was not checked is not done.
6. **Report.** For each item: done (with how it was checked), skipped (why), or
   needs the user (what they must decide or provide, such as credentials).

## 1. Security

- **Password hashing:** Argon2id via a maintained library, with the library's
  recommended parameters. Existing hashes: re-hash on next successful login and
  never force a mass reset. Check: a test registers, logs in, and rejects a
  wrong password.
- **Secrets:** API keys and secrets live on the server, in environment variables
  or a secret manager. None in frontend bundles, client code or git. Check: grep
  the repo and the built bundle for key patterns. Add `.env` to `.gitignore` and
  commit a `.env.example` with names only. If a secret was ever committed, tell
  the user to rotate it. Removing it from the code is not enough.
- **RBAC:** roles and permissions are checked on the server for every protected
  route or action, not just hidden in the UI. Default is deny. Check: tests where
  each role calls a route it may not use and gets 403.
- **SQL injection:** parameterized queries or the ORM's query builder everywhere.
  No string-built SQL from user input. Check: grep for string concatenation or
  template strings in queries.
- **Rate limiting:** on login, signup, password reset, and costly or public
  endpoints. Keep counters in a shared store (Redis) when there is more than one
  instance. Return 429 with `Retry-After`. Check: a test or script that exceeds
  the limit.
- **Cookies:** session cookies set `HttpOnly`, `Secure` and `SameSite=Lax` (or
  `Strict`). Use `SameSite=None` only for cross-site needs, and then add CSRF
  protection. Check: inspect the `Set-Cookie` header.
- **Input validation:** validate type, length, format and range on the server
  with a schema (for example zod, pydantic or Joi). Reject unknown fields. Escape
  output by context to prevent XSS. Client-side checks are for UX only.

## 2. Reliability and monitoring

- **Timeouts:** every outbound call (HTTP, database, Redis, queue) has a timeout,
  and retries use backoff and a cap. No request can hang forever.
- **Structured logging:** JSON logs with level, timestamp, request id, route,
  status and duration. Never log passwords, tokens, or full card or personal data.
- **OpenTelemetry:** traces for incoming requests, database calls and outbound
  HTTP, exported over OTLP to an endpoint set by an environment variable. Put the
  trace id in the logs.
- **P95 latency:** record request duration as a histogram metric per route, and
  give the user the query or dashboard that shows P95.
- **Integration tests:** cover the main user flows end to end against a real
  test database or container, and run them in CI.
- **Backups:** scheduled database backups with retention, plus a written restore
  procedure. Test one restore. A backup that was never restored is untested.
- **Automatic rollback:** the deploy runs a health check and returns to the
  previous release when the check fails. Needs the user's yes (step 3).

## 3. Performance

- **Redis caching:** cache-aside pattern for expensive, read-heavy data.
  - Namespaced keys with a version, for example `app:v1:product:42`.
  - A TTL on every key.
  - Delete or update keys on every write that changes the cached data.
  - Never put private or per-user data under a shared key.
  - If Redis is down, the app keeps working by reading from the database.
  - Redis URL from an environment variable. Local dev via docker compose.
  - Check: a test or log shows a miss, then a hit, then a miss after an update.
- **Debouncing:** search and autocomplete inputs wait about 300 ms after the last
  keystroke. Cancel in-flight requests that are now stale (AbortController).
- **Lazy loading:** `loading="lazy"` on images below the fold. Split code by
  route. Load heavy widgets (maps, charts, editors) on demand.
- **Images:** serve AVIF or WebP with a fallback via `<picture>`. Use responsive
  `srcset` and `sizes`, and set width and height on every image.
- **Pagination:** cursor-based for feeds and large tables, with a maximum page
  size enforced on the server. No endpoint returns an unbounded list.
- **N+1 queries:** use eager loading, joins or a dataloader. Check: count the
  queries for a list page before and after.
- **Query tuning:** add indexes for frequent WHERE, JOIN and ORDER BY columns.
  Check slow queries with `EXPLAIN`. Select only the columns needed.
- **Compression:** Brotli, with gzip as a fallback, for text responses at the
  server or CDN. Check: `curl -H "Accept-Encoding: br" -I` shows
  `content-encoding: br`.

## 4. UI/UX

- **Visual design:** one consistent set of colour, type, spacing and radius
  tokens, taken from the existing design. Do not restyle to a new look the user
  did not ask for.
- **Skeleton loaders:** placeholders shaped like the real content wherever data
  loads. No blank screens.
- **Optimistic UI:** for quick, reversible actions (like, toggle, reorder). Roll
  back and show an error if the server rejects.
- **No layout shift:** reserve space for images, ads, embeds and late content,
  and use `font-display` wisely. Check: Lighthouse CLS under 0.1.
- **Responsive:** test at 360, 768 and 1280 px widths. Touch targets at least
  44 px. No horizontal scroll.
- **Empty states:** a short message plus the next action (create, import, clear
  filters), for every list, search and dashboard.
- **Page transitions:** short (150 to 300 ms) using the View Transitions API or
  the framework's router. Respect `prefers-reduced-motion`.
- Keep accessibility while doing all of this: focus states, labels, contrast,
  and keyboard use.

## 5. Scalability and infrastructure

- **Stateless servers:** sessions, rate-limit counters, caches and uploads live
  in shared stores (Redis, database, object storage), not in process memory or
  on local disk. This is what makes the next two items possible.
- **Horizontal scaling and load balancing:** the app runs as several identical
  instances behind a load balancer, with a `/healthz` endpoint for health checks.
  Needs the user's yes (step 3).
- **Background queues:** email, exports, image processing, webhooks and other
  slow work go to a queue (for example BullMQ, Celery or Sidekiq). The request
  returns at once with a job id or status.
- **Circuit breakers:** wrap calls to external services so repeated failures trip
  the breaker, the app serves a fallback, and the service gets time to recover.
- **Idempotency keys:** payment and other non-repeatable POST endpoints accept an
  `Idempotency-Key` header. The server stores the first result for that key and
  returns it on retries.

## Done when

- Every item is marked done, skipped with a reason, or waiting on the user.
- Tests and the build pass, and are no worse than the baseline from step 1.
- No secrets in code, bundles or git history added by this work.
- The report lists anything the user must do: credentials, rotating secrets,
  approving infrastructure, running migrations.

<!-- prodready (c) 2026 Kushak Dohare. Free for personal and noncommercial use under PolyForm Noncommercial 1.0.0. Commercial use needs a licence: https://github.com/Kkushak16/Prod-Ready/blob/main/COMMERCIAL.md -->
