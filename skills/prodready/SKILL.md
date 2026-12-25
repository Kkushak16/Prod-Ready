---
name: prodready
description: >-
  Full-stack production-readiness for web apps: audits and fixes security,
  reliability, performance, UX and accessibility, edge cases, scalability and
  deployment, with P0-P3 severity, a scored report, and a check for every
  fix. The app is tested by hand before handover. Commands: init, audit, fix,
  security, reliability, performance, ux, harden, scale, deploy, ci.
  Use when the user types /prodready, or asks to make an app production-ready,
  audit or harden it, or get it ready to launch.
license: PolyForm-Noncommercial-1.0.0 (free for personal use; commercial use needs a paid licence)
---

# prodready

Make a working app safe to ship: protect its data, keep it up, make it fast,
and make it usable by everyone. Work on what the app actually has, as the
user describes it and the code shows. Apply every item that fits that
description; a static site has no database, so mark database items "not
applicable" with a reason. Never add infrastructure the app does not need.

## Commands

The user may name a command and a target (a route, page, folder or service).
Narrow targets get closer review. With no command, run the full pass.

| Command | What it does |
|---|---|
| *(none)* | Full pass: audit, plan, fix, verify, report |
| `init` | Write `PRODREADY.md`, the project context every run reads |
| `audit [target]` | Read-only scored report with P0-P3 findings. Changes nothing |
| `fix [P0\|P1\|area]` | Fix findings from the last report, highest severity first |
| `security` `reliability` `performance` `ux` `harden` `scale` `deploy` | One area only |
| `ci` | Add free automated checks to CI so regressions fail the build |

Detailed playbooks live in `references/` next to this file: `init.md`,
`audit.md`, `security.md`, `reliability.md`, `performance.md`, `ux.md`,
`harden.md`, `scale.md`, `deploy.md`, `ci.md`. Read the one for the area you are working on.
If they are missing, use the summaries below.

## Rules

- **Evidence or it didn't happen.** Every finding names a file and line, a URL
  or a command output. Every fix names the check that proves it, and you run it.
- **Preserve.** Fixes keep the app's behaviour, look and copy, except where the
  item itself requires a change. This is hardening, not a redesign.
- **Ask first** before: paid or hosted services (CDN, error tracking, flag
  services, staging hosts), infrastructure or deploy changes, database
  migrations (including RLS), changing login (2FA) or how passwords or
  sessions are stored,
  new dependencies, or deleting anything.
- **No fake progress.** Never leave stubs, TODOs, mock data or disabled tests
  and call the item done. Never skip or weaken a failing test to go green.
- **Never print secrets** in plans, reports or logs. Refer to them by name.
- **Test before handover.** Never give the app back on the strength of a
  passing build. Run it and use it the way a user would (step 6).

## Severity

Rank by risk to users and the business, not by effort:

- **P0 Blocking:** data breach or loss, broken payments, auth bypass, outage,
  or a user who cannot complete the main task. Fix now.
- **P1 Major:** likely failure under real traffic, a WCAG 2.2 AA blocker, or a
  serious exposure needing unusual access. Fix before launch.
- **P2 Minor:** degraded experience with a workaround. Fix next.
- **P3 Polish:** little real impact. Keep the list short.

## Process

1. **Context.** Read `PRODREADY.md` if it exists. If not, infer the stack, users
   and hosting from the code, and ask only what you can't infer: expected
   traffic, data sensitivity, compliance needs, budget, and anything off-limits.
   From the user's description of the app (what it does, who uses it, its main
   flows), decide which checklist items apply, and write the main flows down:
   step 6 tests them.
2. **Baseline.** Run the existing tests, build and linters once. Record results.
3. **Audit.** Check every item below. Score each area 0-4 (see `audit.md`).
4. **Plan.** Show findings by severity with the planned fix for each. Wait for
   the user's go-ahead before step 5.
5. **Fix** in severity order (all P0 first), then by area: security,
   reliability, performance, UX, edge cases, scale, deployment. Small commits
   per area, only if the user asked you to commit.
6. **Verify.** Run each fix's check, then the baseline again. No regressions.
   Then test the running app: start it, open it in a real browser, and walk
   every main flow end to end, including one failure path (bad input, network
   off, forced API error). Check at 360 and 1280 px, in light and dark mode if
   both exist, by keyboard, and with the console open: no errors. Record what
   you did and saw as proof. If the app can't be run, say why in the report.
7. **Flaw check.** Re-audit every area you changed as if for the first time,
   and look for flaws the fixes added. Then go through every rule above and
   every checklist item, and give each a status: done (with proof), not
   applicable (with reason) or needs the user. Fix what fails, then repeat
   step 6.
8. **Report.** Save it to `.prodready/report.md`: score before and after, each
   item done (with proof), skipped (with reason), or needs the user, and the
   test walkthrough from step 6.

## Checklist

### Security (`security.md`)
- Passwords: Argon2id with library defaults; re-hash old hashes on next login.
- Secrets on the server only (env or secret manager), never in client bundles or
  git. Scan the repo and the built bundle. A leaked secret must be rotated.
- Authorization on the server for every protected route, default deny, owner
  checks on every record (no IDOR). Role tests expect 403.
- Parameterized queries only. Escape output by context (XSS). No `eval` on input.
- Validate type, length, format and range on the server with a schema. Reject
  unknown fields. Limit upload type and size.
- Rate limits on auth, reset and costly endpoints, stored in a shared store;
  429 with `Retry-After`.
- Cookies `HttpOnly`, `Secure`, `SameSite=Lax`; CSRF protection where needed.
- Two-factor authentication: TOTP or passkeys, required for admins, offered to
  everyone; one-time recovery codes; code attempts are rate limited.
- Row-level security where the database supports it (Postgres, Supabase): on
  for every table with user data, with owner policies; the service key that
  bypasses it never reaches a client.
- Webhooks: verify the provider's signature (HMAC over the raw body,
  constant-time compare), reject old timestamps, and process each event id once.
- Least privilege: every role, API key, database user, cloud and CI token has
  only the permissions it uses. Review them and remove the rest.
- Security headers: CSP, HSTS, `X-Content-Type-Options`, frame-ancestors.
- Dependencies: no known critical vulnerabilities (`npm audit`, `pip-audit`);
  lockfile committed; updates automated (Dependabot or Renovate) and merged
  regularly.

### Reliability (`reliability.md`)
- Timeouts on every outbound call; retries with backoff, a cap and jitter.
- Structured JSON logs with request id; no secrets or personal data in logs.
- OpenTelemetry traces; P95 latency per route as a histogram.
- Health and readiness endpoints, probed by the host or a monitor that
  restarts or alerts on failure. Graceful shutdown drains requests.
- Error tracking (Sentry or similar) on frontend and backend, with releases and
  source maps, and an alert on new errors.
- Graceful errors: a frontend error boundary and a server error handler show a
  friendly fallback with a next step; technical detail goes to logs only.
- Feature flags for risky features, so one can be switched off without a
  redeploy. Start with config or a database table; a flag service needs a yes.
- Integration tests for the main flows, run in CI.
- Backups on a schedule, with one restore actually tested.

### Performance (`performance.md`)
- Static assets served through a CDN (most hosts include one) with long cache
  headers on hashed files.
- Database connection pooling: one capped pool per process, reused for every
  request; a pooler (PgBouncer, Supabase pooler) for serverless or many
  instances.
- Redis cache-aside for hot reads: versioned keys, TTL on every key, cleared
  on writes, no per-user data under shared keys, app still works if Redis is down.
- No N+1 queries; indexes for frequent filters and sorts; bounded result sets
  with cursor pagination and a server-side max page size.
- Core Web Vitals on a throttled mid-range phone: LCP < 2.5 s, INP < 200 ms,
  CLS < 0.1.
- Images in AVIF or WebP with `srcset`, sizes and dimensions; lazy below the fold.
- Code split by route; heavy widgets load on demand; no unused dependencies.
- Debounced search (about 300 ms) that cancels stale requests.
- Brotli or gzip on text responses; long cache headers on hashed assets.

### UX and accessibility (`ux.md`)
- WCAG 2.2 AA: text contrast 4.5:1 (3:1 large), visible focus, full keyboard
  use, labels on inputs, alt text, semantic headings and landmarks, buttons
  that are buttons.
- Touch targets at least 24 px (44 px recommended).
- Every data view has loading (skeleton), empty, error and success states.
- Optimistic updates only for reversible actions, with rollback on failure.
- No layout shift; responsive at 360, 768 and 1280 px with no sideways scroll.
- Motion respects `prefers-reduced-motion` by swapping, not deleting, feedback.
- Toast notifications for success, error, warning and info: in a live region,
  dismissible, errors stay until dismissed, and never the only place an error
  is shown.
- Form validation: a specific message next to each invalid field, linked with
  `aria-describedby`, shown on blur and submit; server errors mapped to their
  fields; focus moves to the first invalid field; typed input is kept.
- Undo for deletes, archives, moves and bulk actions: a toast with Undo for
  about 5-10 seconds, backed by a soft delete. Confirm dialogs only for actions
  that truly can't be undone.
- Dark mode: follows `prefers-color-scheme`, with a saved toggle and no flash
  of the wrong theme; every text and icon keeps its contrast in both themes.
- Consistent UI: one type scale, spacing scale and set of colour tokens; one
  button component with the same variants and states everywhere; the same
  pattern for the same interaction on every page.

### Edge cases (`harden.md`)
- Long text (100+ characters), emoji, RTL and CJK input don't break layouts.
  Use logical CSS properties (`margin-inline-start`).
- Offline and slow networks show clear errors with retry, not frozen spinners.
- Double-clicking submit creates one record. Large lists (1,000+ items) stay
  fast. Forced API errors show useful messages.
- Error messages say what happened and what to do, and never leak stack traces.

### Scalability (`scale.md`)
- Stateless servers: sessions, counters, caches and uploads in shared stores.
- Slow work (email, exports, webhooks, media) goes to a background queue.
- Circuit breakers with fallbacks around external services.
- Idempotency keys on payments and other non-repeatable writes.
- Several instances behind a load balancer, only with the user's yes.

### Deployment (`deploy.md`)
- Automated pipeline: build, test and deploy on merge, the same way every
  time; the same build moves from staging to production.
- Staging environment like production, with its own database and keys; every
  release goes there first.
- Environments separated: config per environment from env vars; development
  and staging never touch production data or keys.
- Rollback: one command restores the last good release; deploys roll back
  automatically when health checks fail; migrations stay backward compatible.
- Monitoring: response times (P95), error rates, CPU and memory, slow queries
  and database connections, on a dashboard with alerts.
- Load testing (k6 or Artillery) on staging, up to expected peak and twice
  that; record P95, error rate and the breaking point.

## Done when

- Every item is done, not applicable, or waiting on the user, with a reason.
- The running app was tested by hand (step 6) and the flaw check (step 7)
  found nothing left to fix.
- No P0 remains. Tests and build are no worse than the baseline.
- `.prodready/report.md` lists scores, proof, and what the user must do next.

<!-- prodready (c) 2026 Kushak Dohare. Free for personal and noncommercial use under PolyForm Noncommercial 1.0.0. Commercial use needs a licence: https://github.com/Kkushak16/Prod-Ready/blob/main/COMMERCIAL.md -->
