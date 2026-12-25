<p align="center"><img src="assets/icon.png" width="96" alt="prodready logo"></p>

# prodready

**Type `/prodready` and your AI coding agent audits and hardens your whole app for production:** security, reliability, performance, UX and accessibility, edge cases, scalability and deployment. Findings are ranked P0 to P3, every fix is checked, and you get a scored report of what was done, what was skipped, and what still needs you.

Works with Claude Code, Codex, Antigravity, Gemini CLI, Cursor, Windsurf, GitHub Copilot, and any agent that reads `AGENTS.md` or Agent Skills.

<p>
<a href="LICENSE"><img alt="Free for personal use" src="https://img.shields.io/badge/personal%20use-free-2ea44f"></a>
<a href="COMMERCIAL.md"><img alt="Commercial licence available" src="https://img.shields.io/badge/commercial-licence-0b6ff2"></a>
<img alt="Version 2.2.0" src="https://img.shields.io/badge/version-2.2.0-555">
</p>

> **Free for personal and noncommercial use.** Using it on paid work or in a company? You need a [commercial licence](COMMERCIAL.md). Companies can evaluate it free for 30 days.

## The problem

Ask an agent to "make this production-ready" and you get a few random fixes. It might add caching but no cache invalidation. It might hide an admin button but leave the API route open. It might add a load balancer to an app that keeps sessions in memory. Nothing is checked, nothing is ranked, and you can't tell what was skipped.

Design tools catch some of this on the frontend. Nothing covers the whole stack: the database, the API, the infrastructure and the interface together.

## The solution

One skill that audits and fixes the whole app, in seven areas, and tests it by hand before handing it back. Every item says what "done" looks like and how the agent proves it.

| Area | What the agent checks and fixes |
|------|---------------------|
| **Security** | Argon2id passwords, 2FA, refresh token rotation, single-use invite links, server-only secrets, authorization and record ownership (no IDOR), row-level security, parameterized queries, XSS, input and upload validation, rate limits, CSRF, webhook signatures, HTTPS, CSP and security headers, vulnerable dependencies |
| **Reliability** | Timeouts and retries, structured logs, OpenTelemetry traces, P95 latency, error tracking, error boundaries, health checks, uptime monitoring, graceful shutdown, dead letter queues, versioned migrations, integration tests, tested backups |
| **Performance** | Redis caching with invalidation, N+1 queries, indexes, cursor pagination, Core Web Vitals (LCP, INP, CLS), AVIF/WebP images, code splitting, parallel and deduplicated requests, debouncing and throttling, virtualized lists, needless re-renders, memory leaks, browser caching, CDN, compression |
| **UX and accessibility** | WCAG 2.2 AA (contrast, keyboard, focus, labels, semantics), touch targets, loading, empty and error states with retry, instant feedback, form validation, undo, scroll restoration, design tokens, dark mode, no layout shift, responsive layouts, reduced motion |
| **Edge cases** | Long text, emoji, right-to-left and CJK text, offline and slow networks, double submits, large data, forced API errors, session expiry, concurrent edits |
| **Scalability** | Stateless servers, object storage, background queues, backpressure, circuit breakers, idempotency keys, and, only when measurements justify them, load balancing, autoscaling, read replicas and partitioning |
| **Deployment** | Automated pipeline, staging, separate environments, rollback, backward-compatible migrations, monitoring, load testing |

See a shortened real run in [EXAMPLES.md](EXAMPLES.md).

## Commands

```
/prodready                       full pass: audit, plan, fix, verify, report
/prodready init                  write PRODREADY.md, the project context every run reads
/prodready audit [target]        read-only scored report with P0-P3 findings
/prodready fix P0                fix the blocking findings from the last report
/prodready security checkout     one area, one target
/prodready ci                    add free CI gates so fixes stay fixed
```

Areas: `security`, `reliability`, `performance`, `ux`, `harden`, `scale`, `deploy`. A target can be a route, page, folder or service. Narrow targets get a closer review.

## How it works

1. **Context.** It reads `PRODREADY.md`: your stack, traffic, sensitive data, compliance, budget and what's off-limits. If the file doesn't exist, it works out what it can from the code and asks only the rest.
2. **Baseline.** It runs your tests, build and linters once, so it can prove nothing got worse.
3. **Audit.** Every finding gets a severity (P0 blocking to P3 polish) and evidence: a file and line, a header, a query count. Each area gets a score from 0 to 4.
4. **Plan, then ask.** You see the findings and planned fixes before any code changes. Paid services, infrastructure, migrations, password storage and new dependencies always need your yes.
5. **Fix and verify.** All P0s first, then by area. Each fix runs its check: a test, a curl command, a Lighthouse score.
6. **Report.** It saves `.prodready/report.md` with the score before and after, the proof for each fix, and what still needs you.

The main skill stays small (about 10 KB). Detailed playbooks for each area load only when the agent works on that area, so you don't pay for context you don't use.

## Install

### Claude Code (plugin)

```
/plugin marketplace add Kkushak16/Prod-Ready
/plugin install prodready@prodready
```

Then type `/prodready` in any project.

### Codex (plugin)

```bash
codex plugin marketplace add Kkushak16/Prod-Ready
codex plugin add prodready@prodready
```

Then type `$prodready`, or pick it from `/skills`.

### Antigravity (plugin)

```bash
agy plugin install https://github.com/Kkushak16/Prod-Ready
```

Then type `/prodready` in the agent panel or the CLI. Run `/skills reload` if it doesn't show up.

### Gemini CLI (extension)

```bash
gemini extensions install https://github.com/Kkushak16/Prod-Ready
```

Then type `/prodready`.

### Cursor

Copy [`.cursor/commands/prodready.md`](.cursor/commands/prodready.md) into your project's `.cursor/commands/` folder, or into `~/.cursor/commands/` for every project. Then type `/prodready`.

For the detailed playbooks, also copy the [`skills/prodready/references`](skills/prodready/references) folder into your project at the same path.

[`.cursor/rules/prodready.mdc`](.cursor/rules/prodready.mdc) is also included if you'd rather use it as a rule the agent pulls in when relevant.

### Windsurf

Copy [`.windsurf/workflows/prodready.md`](.windsurf/workflows/prodready.md) into your project's `.windsurf/workflows/` folder. Then type `/prodready`.

### GitHub Copilot (VS Code)

Copy [`.github/prompts/prodready.prompt.md`](.github/prompts/prodready.prompt.md) into your project's `.github/prompts/` folder. Then type `/prodready` in Copilot Chat.

### Any agent with Agent Skills

Copy the [`skills/prodready`](skills/prodready) folder into your agent's skills folder, for example `~/.agents/skills/`, `~/.claude/skills/` or `~/.cursor/skills/`.

### Any agent that reads AGENTS.md

Append [`AGENTS.md`](AGENTS.md) to your project's `AGENTS.md`. Then ask the agent to "run prodready" or "make this app production-ready".

## Usage

```
/prodready
/prodready audit
/prodready security the checkout service, we're on Postgres and Redis Cloud
/prodready fix P1
/prodready harden the signup form
```

Run `/prodready init` once per project to save your context, then `audit` to see where you stand.

## How to know it's working

- You get a plan table before any code changes.
- The agent asks before adding services, touching infrastructure or migrating data.
- Each change comes with its check, such as a test or a curl command, not just "done".
- The final report has no silent gaps: every item is done, skipped with a reason, or handed to you.

## Customize

Run `/prodready init` to save your stack, traffic, compliance and budget in `PRODREADY.md`. Add project-specific rules under its **Decisions** heading, or in your `AGENTS.md` or `CLAUDE.md`, for example:

```markdown
## Project rules for prodready
- We use Postgres 16 and Drizzle ORM. Never write raw SQL.
- Redis is Upstash; use the REST client, not ioredis.
- Logs go to Axiom; use the existing logger in src/lib/log.ts.
```

## Tradeoff

prodready is thorough and asks before big moves. On a small script or a prototype, run one area or `audit` instead of the full pass.

## prodready and Impeccable

[Impeccable](https://github.com/pbakaus/impeccable) is an excellent design tool: it steers how a frontend looks and catches AI design clichés. prodready borrows some of its best ideas, credited in [NOTICE.md](NOTICE.md), and covers what a design tool doesn't:

| | Impeccable | prodready |
|---|---|---|
| Focus | Visual design and frontend craft | The whole app: data, API, infrastructure and interface |
| Security, reliability, scale | Frontend side only (input validation, error states, loading speed) | Core of the checklist, backend and infrastructure included |
| Setup | `npx` installer and a bundled engine binary (also a CLI detector, live mode and browser extension) | Plain Markdown. Nothing to install or run |
| Before risky changes | Asks about design direction, then finishes the job | Always asks before paid services, infrastructure, migrations and new dependencies |
| Severity | P0-P3 by user impact | P0-P3 by risk, where data loss, breaches and broken payments are always P0 |

They work well together: Impeccable for how it looks, prodready for whether it's safe to ship.

## For contributors

[`skills/prodready/SKILL.md`](skills/prodready/SKILL.md) is the only file to edit. The copies for each agent are generated from it:

```bash
python scripts/sync.py          # regenerate every agent's copy
python scripts/sync.py --check  # fail if a copy is out of date (CI runs this)
```

Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request: contributions can be included in the paid commercial licence. Changes are listed in [CHANGELOG.md](CHANGELOG.md).

## License

**Free** for personal use, study, hobby projects, and charities, schools, public research bodies and government institutions, under the [PolyForm Noncommercial License 1.0.0](LICENSE).

**Paid** for commercial use: freelance and client work, companies, agencies, and anyone bundling prodready into something they sell. See [COMMERCIAL.md](COMMERCIAL.md) for tiers and how to buy, or [request a licence](https://github.com/Kkushak16/Prod-Ready/issues/new?template=commercial-license.yml).

Copyright © 2026 Kushak Dohare. Parts adapt ideas from Impeccable (Apache 2.0); see [NOTICE.md](NOTICE.md).
