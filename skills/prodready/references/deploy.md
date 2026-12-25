# deploy: shipping and running in production

The goal: every release goes out the same tested way, can be undone in
minutes, and is watched once it is live. Ask before changing hosting, adding a
staging host or editing deploy config: it costs money and changes how the user
ships.

## Checks and how to prove them

| Item | How to find problems | Proof the fix works |
|---|---|---|
| Automated pipeline | Deploys run by hand from a laptop; no build or test step before deploy | A merge to the main branch builds, tests and deploys with no manual step; a failing test stops the deploy |
| Staging | Changes go straight to production | A staging URL with its own database and keys; the pipeline deploys there first, and production uses the same build |
| Environment separation | One `.env` for everything; production keys in development; staging reading the production database | Each environment has its own config from env vars; a grep shows no production URLs or keys in dev or staging config |
| Rollback | No way back except a new fix | One command or click restores the last good release, timed and written down; a failed health check rolls back on its own |
| Safe migrations | Migrations that drop or rename columns the old release still reads | Expand, then contract: add the new shape, ship code that uses it, remove the old shape in a later release |
| Monitoring | No dashboard; nobody would notice slow pages or a full database | A dashboard shows P95 response time, error rate, CPU and memory, slow queries and connection count, with alerts on each |
| Load testing | Never tested beyond one user | A k6 or Artillery script ramps to expected peak and twice that on staging; P95, error rate and the breaking point are in the report |

## Notes

- **Use what the host gives you.** Vercel, Netlify, Render and Fly have preview
  or staging environments, instant rollback and basic metrics. Turn those on
  before adding anything new.
- **Load tests hit staging, never production**, and never a third-party API
  you'd pay for or get banned from. Stub those.
- **A static site** still needs the pipeline, previews, rollback and
  environment separation. Monitoring is uptime plus Core Web Vitals.
