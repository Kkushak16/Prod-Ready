# Changelog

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
