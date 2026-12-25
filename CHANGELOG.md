# Changelog

## 2.2.0 (2026-12-26)

- Performance: parallel and deduplicated requests, client-side data caching, throttled scroll and resize handlers, list virtualization, profiled React re-renders, memory leak checks.
- UX: feedback within 100 ms, retry on every error state, scroll and filter restoration, live form validation after first touch, tokens for shadows and type, stronger contrast for outdoor use.
- Security: refresh token rotation with reuse detection, single-use expiring invite and reset links, HTTPS enforcement, content-based upload checks, stricter CSP and CSRF checks.
- Scalability: object storage, backpressure, autoscaling limits, read replicas and partitioning, with an order to try them in.
- Reliability: dead letter queues, uptime monitoring, versioned migrations, scheduled restore tests.
- Process: one change at a time, measured before and after; console, network and memory checks; architecture and config changes recorded in the report.
- Fixed: the Windsurf workflow had grown past Windsurf's 12,000-character limit. The main checklist is shorter, detail moved to the playbooks, and `sync.py` now fails if the limit is passed.

## 2.1.0 (2026-12-25)

- New area and command: `deploy` (automated pipeline, staging, environment separation, rollback, safe migrations, monitoring, load testing). Audits now score seven areas out of 28.
- Security: two-factor authentication, row-level security, webhook signature checks, least-privilege access reviews, automated dependency updates.
- Reliability: error tracking, graceful error fallbacks, feature flags, monitored health checks.
- Performance: CDN for static assets, database connection pooling.
- UX: toast notifications, field-specific form validation, undo, dark mode without a theme flash, consistent type, spacing and buttons.
- Process: items are chosen from the user's description of the app; the running app is tested by hand before handover; a final flaw check gives every rule and item a status.

## 2.0.0 (2026-12-25)

- New commands: `init` (writes `PRODREADY.md`, read on every run), `audit` (read-only scored report), `fix` (works from the last report), one command per area (`security`, `reliability`, `performance`, `ux`, `harden`, `scale`), and `ci` (free CI gates).
- P0-P3 severity ranked by risk, a 0-4 score per area, and a saved report in `.prodready/report.md`.
- New area: edge cases (long text, emoji, RTL and CJK, offline, double submits, large data, forced errors, session expiry, concurrent edits).
- Deeper checks: IDOR, XSS, uploads, security headers, SSRF, dependency audits, health checks, graceful shutdown, Core Web Vitals targets, WCAG 2.2 AA, design tokens and dark mode, connection pools.
- New rules: evidence for every finding, preserve the existing design, and no stubs or skipped tests reported as done.
- Detailed playbooks in `skills/prodready/references/`, loaded only for the area being worked on.
- Ideas adapted from Impeccable (Apache 2.0), credited in NOTICE.md.

## 1.1.0 (2026-12-25)

- Licence changed to PolyForm Noncommercial 1.0.0: free for personal and noncommercial use, with a paid licence for commercial use. See [COMMERCIAL.md](COMMERCIAL.md).
- Added a 30-day commercial evaluation permission.
- Added the licence notice to the skill, so it travels with every copy.
- Added issue forms for commercial licence requests and bug reports, plus an example run.

## 1.0.0 (2026-12-25)

- First release: the prodready skill, plugins for Claude Code, Codex, Antigravity and Gemini CLI, and copy-in files for Cursor, Windsurf, GitHub Copilot and AGENTS.md.
