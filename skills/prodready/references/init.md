# init: write PRODREADY.md

`PRODREADY.md` sits at the project root. Every prodready run reads it first, so
the agent stops asking the same questions and stops guessing at scale, budget or
compliance.

## Steps

1. **If it exists,** read it and ask only what looks stale or missing. Don't
   reopen confirmed answers without a reason.
2. **Explore** before asking: package files, framework config, Dockerfiles, CI,
   infrastructure files, `.env.example`, database schema, auth setup, and
   existing tests. Write down what the code proves.
3. **Ask only what code can't tell you,** in one short message:
   - Who uses it, and how many at peak (users, requests per second)?
   - What data does it hold? Personal, health, payment, children's data?
   - Compliance: GDPR, HIPAA, PCI DSS, SOC 2, none?
   - Hosting, and the monthly budget for new services?
   - Anything off-limits (vendors, rewrites, downtime windows)?
4. **Write the file** using the template below. Mark guesses with `(inferred)`
   so the user can correct them.

## Template

```markdown
# PRODREADY

## App
One line on what the app does and for whom.

## Stack
Frontend, backend, database, cache, queue, hosting, CI. Versions where they matter.

## Scale
Current and expected peak traffic. Data volume.

## Data and compliance
Sensitive data held. Regulations that apply.

## Budget and limits
Monthly budget for new services. Vendors or changes that are off-limits.

## Commands
How to install, run, test, build and deploy.

## Decisions
Choices already made, so later runs don't reopen them.
Example: "Load balancing deferred until 1,000 daily users (2026-12-25)."
```

## Done when

The file exists, every section is filled or marked "unknown", and the user has
seen it.
