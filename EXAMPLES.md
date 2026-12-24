# Example run

A shortened `/prodready` run on a small Next.js + Postgres app with no cache, no rate limiting and plain-text logs. Your agent's wording will differ; the shape is the same.

## 1. Survey and baseline

> Stack: Next.js 15 (App Router), Postgres via Prisma, deployed on one Fly.io machine. No Redis. Tests: 14 unit tests, all pass. Build: passes.

## 2. Plan (shown before any change)

| Item | Applies? | Now | Planned change |
|---|---|---|---|
| Password hashing | Yes | bcrypt, cost 10 | Argon2id, re-hash on next login |
| Secrets | Yes | `STRIPE_KEY` used in a client component | Move the call to a server action, rotate the key |
| Rate limiting | Yes | None | Limit login and signup, 429 with `Retry-After` |
| Redis caching | Yes | None | Cache-aside for `/api/products`, 5 min TTL, cleared on product update |
| N+1 queries | Yes | Order list runs 51 queries | Prisma `include` for line items |
| Load balancing | Not yet | One machine | Skipped: sessions are already in the database, so scaling later needs no code change |
| Backups | Yes | Fly volume snapshots, never restored | Needs you: confirm the retention and restore target |

> I need your OK before: adding a Redis host (Upstash free tier fits), and the Argon2id switch.

## 3. Verify (one line per change)

- Secrets: `grep -r "sk_live" .next/` finds nothing. **Rotate the old Stripe key; it shipped to browsers.**
- N+1: the order list went from 51 queries to 2 (Prisma query log).
- Redis: test log shows `MISS`, then `HIT`, then `MISS` after a product update.
- Rate limit: the 6th login attempt in a minute returns 429.

## 4. Report

- **Done (9):** each with its check, as above.
- **Skipped (4):** load balancing, circuit breakers, background queues (no slow jobs yet), idempotency keys (payments go through Stripe Checkout, which handles it).
- **Needs you (2):** rotate the Stripe key; confirm the backup retention.
