<p align="center"><img src="assets/icon.png" width="96" alt="prodready logo"></p>

# prodready

**Type `/prodready` and your AI coding agent hardens your app for production:** security, reliability, performance, UI/UX and scalability. It checks every change and tells you what it did, what it skipped, and what still needs you.

Works with Claude Code, Codex, Antigravity, Gemini CLI, Cursor, Windsurf, GitHub Copilot, and any agent that reads `AGENTS.md` or Agent Skills.

<p>
<a href="LICENSE"><img alt="Free for personal use" src="https://img.shields.io/badge/personal%20use-free-2ea44f"></a>
<a href="COMMERCIAL.md"><img alt="Commercial licence available" src="https://img.shields.io/badge/commercial-licence-0b6ff2"></a>
<img alt="Version 1.1.0" src="https://img.shields.io/badge/version-1.1.0-555">
</p>

> **Free for personal and noncommercial use.** Using it on paid work or in a company? You need a [commercial licence](COMMERCIAL.md). Companies can evaluate it free for 30 days.

## The problem

Ask an agent to "make this production-ready" and you get a few random fixes. It might add caching but no cache invalidation. It might hide an admin button but leave the API route open. It might add a load balancer to an app that keeps sessions in memory. Nothing is checked, and you can't tell what was skipped.

## The solution

One checklist with 34 items in five areas. Each item says what "done" looks like and how the agent proves it.

| Area | What the agent does |
|------|---------------------|
| **Security** | Argon2id password hashing, secrets kept on the server, server-side RBAC, parameterized queries, rate limiting, secure cookies, server-side input validation |
| **Reliability** | Timeouts on every outbound call, structured JSON logs, OpenTelemetry traces, P95 latency metrics, integration tests, tested backups, automatic rollback |
| **Performance** | Redis caching with invalidation, debounced search, lazy loading, AVIF/WebP images, cursor pagination, N+1 query fixes, indexes, Brotli compression |
| **UI/UX** | Skeleton loaders, optimistic UI with rollback, no layout shift, responsive at 360/768/1280 px, empty states, smooth transitions that respect reduced motion |
| **Scalability** | Stateless servers, background queues, load balancing, circuit breakers, idempotency keys for payments |

See a shortened real run in [EXAMPLES.md](EXAMPLES.md).

## How it works

1. **Survey.** The agent reads your code, finds the stack, and runs your tests and build once as a baseline.
2. **Plan.** It shows you a table of every item: does it apply, what exists now, what it will change. A static site doesn't get Redis. Items that don't fit are skipped with a reason.
3. **Ask first.** Before anything costly or risky, it asks: paid services, infrastructure, database migrations, password or session storage, new dependencies.
4. **Build in order.** Security, then reliability, performance, UI/UX, scalability. Security comes first because the rest is wasted on an app that leaks data.
5. **Verify.** Every change has a named check: a test, a header, a query count, a Lighthouse score.
6. **Report.** Each item ends as done (with proof), skipped (with a reason), or needs you (credentials, approvals, secrets to rotate).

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
/prodready only the security section
/prodready the checkout service, we're on Postgres and Redis Cloud
```

You can name a part of the app, an area, or your stack. Otherwise the agent works it out.

## How to know it's working

- You get a plan table before any code changes.
- The agent asks before adding services, touching infrastructure or migrating data.
- Each change comes with its check, such as a test or a curl command, not just "done".
- The final report has no silent gaps: every item is done, skipped with a reason, or handed to you.

## Customize

Add your own rules after the checklist in your project's `AGENTS.md` or `CLAUDE.md`, for example:

```markdown
## Project rules for prodready
- We use Postgres 16 and Drizzle ORM. Never write raw SQL.
- Redis is Upstash; use the REST client, not ioredis.
- Logs go to Axiom; use the existing logger in src/lib/log.ts.
```

## Tradeoff

prodready is thorough and asks before big moves. On a small script or a prototype, ask for one area instead (`/prodready only performance`).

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

Copyright © 2026 Kushak Dohare.
