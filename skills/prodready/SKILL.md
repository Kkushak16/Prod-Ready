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
  item itself requires a change. Follow the project's architecture and
  conventions. This is hardening, not a redesign.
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
   reliability, performance, UX, edge cases, scale, deployment. One change at a
   time, tested before the next. For speed, measure before and after, and undo
   what didn't help. Commit per area only if the user asked.
6. **Verify.** Run each fix's check, then the baseline again. No regressions.
   Then test the running app: start it, open it in a real browser, and walk
   every main flow end to end, including one failure path (bad input, network
   off, forced API error). Check at 360 and 1280 px, in light and dark mode if
   both exist, by keyboard, with the console and network tabs open: no errors,
   failed requests or steadily growing memory. Record what you did and saw. If the app can't be run, say why in the report.
7. **Flaw check.** Re-audit every area you changed as if for the first time,
   and look for flaws the fixes added. Then go through every rule above and
   every checklist item, and give each a status: done (with proof), not
   applicable (with reason) or needs the user. Fix what fails, then repeat
   step 6.
8. **Report.** Save it to `.prodready/report.md`: score before and after, each
   item done (with proof), skipped (with reason), or needs the user, the test
   walkthrough, and every architecture or config change made.

## Checklist

One line per item. The playbook named in each heading has how to find the
problem and how to prove the fix.

### Security (`security.md`)
- Passwords: Argon2id; re-hash old hashes on next login. 2FA (TOTP or passkeys)
  required for admins, offered to everyone.
- Secrets on the server only, never in client bundles or git; rotate any leak.
- Authorization on the server for every route, default deny, owner checks on
  every record (no IDOR). Row-level security where the database has it.
- Refresh tokens rotate on every use; reusing an old one ends that session.
- Invite, reset and magic links: random, expiring, single-use.
- Parameterized queries only; output escaped by context (XSS); every input
  validated on the server with a schema.
- Uploads: size limit, type checked by content, random names, stored safely.
- Rate limits on auth, APIs and costly endpoints; 429 with `Retry-After`.
- Cookies `HttpOnly`, `Secure`, `SameSite`; CSRF protection where cookies
  authenticate; webhooks signature-checked and processed once.
- HTTPS everywhere with HSTS; strict CSP and the other security headers.
- Least privilege for every role, key and token. No known critical
  vulnerabilities in dependencies; updates automated.

### Reliability (`reliability.md`)
- Timeouts on every outbound call; retries with backoff, jitter and a cap.
- Structured JSON logs with request id and no personal data; OpenTelemetry
  traces; P95 latency per route; error tracking with alerts.
- Health and readiness endpoints; uptime monitoring that alerts someone;
  graceful shutdown.
- Error boundaries and a server error handler with a friendly next step.
- Failed jobs land in a dead letter queue that is watched and can be replayed.
- Versioned migrations with a tested way back. Scheduled backups, with restores
  tested regularly.
- Integration tests for the main flows in CI; feature flags for risky features.

### Performance (`performance.md`)
- Core Web Vitals on a throttled phone: LCP < 2.5 s, INP < 200 ms, CLS < 0.1.
- CDN, compression, and long browser caching for hashed assets.
- Redis cache-aside for hot reads, cleared on writes; app works without it.
- No N+1 queries; indexes; cursor pagination; pooled database connections.
- Independent requests run in parallel; identical ones are deduplicated and
  cached on the client.
- Search debounced, scroll and resize throttled; stale requests cancelled.
- Code split by route; heavy widgets and images (AVIF or WebP) load on demand.
- Long lists virtualized; needless re-renders removed where profiling shows
  them; no memory leaks.

### UX and accessibility (`ux.md`)
- WCAG 2.2 AA: contrast, visible focus, full keyboard use, labels, semantics;
  touch targets 24 px or more.
- Every data view has loading, empty, error (with retry) and success states.
- Every click or tap shows a response within 100 ms; optimistic updates only
  for reversible actions, with rollback.
- Specific form errors next to each field, live once a field has been touched.
- Toasts in a live region; undo for deletes and bulk actions.
- Scroll position and filters survive Back. No layout shift; works at 360, 768
  and 1280 px. Motion respects `prefers-reduced-motion`.
- Design tokens for colour, type, spacing, shadow and radius; one component per
  job; dark mode without a flash.

### Edge cases (`harden.md`)
- Long text, emoji, RTL and CJK don't break layouts.
- Offline and slow networks show clear errors with retry.
- Double submits create one record; large lists stay fast; expired sessions and
  forced API errors show useful messages, never stack traces.

### Scalability (`scale.md`)
- Stateless servers; uploads and media in object storage, not on local disk.
- Slow work goes to a background queue.
- Backpressure: bounded queues and concurrency; shed load with 429 or 503.
- Circuit breakers around external services; idempotency keys on payments.
- Only when measurements justify it, and with the user's yes: load balancing,
  autoscaling, read replicas, table partitioning.

### Deployment (`deploy.md`)
- Automated build, test and deploy; staging first, with its own database and
  keys; environments separated.
- One-command rollback; backward-compatible migrations.
- Dashboard and alerts for P95, errors, CPU, memory and slow queries.
- Load test on staging to find the breaking point.

## Done when

- Every item is done, not applicable, or waiting on the user, with a reason.
- The running app was tested by hand (step 6) and the flaw check (step 7)
  found nothing left to fix.
- No P0 remains. Tests and build are no worse than the baseline.
- `.prodready/report.md` lists scores, proof, and what the user must do next.

<!-- prodready (c) 2026 Kushak Dohare. Free for personal and noncommercial use under PolyForm Noncommercial 1.0.0. Commercial use needs a licence: https://github.com/Kkushak16/Prod-Ready/blob/main/COMMERCIAL.md -->
