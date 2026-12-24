# Example run

A shortened `/prodready` run (full pass, after `/prodready init`) on a small Next.js + Postgres app with no cache, no rate limiting and plain-text logs. Your agent's wording will differ; the shape is the same.

## 1. Survey and baseline

> Stack: Next.js 15 (App Router), Postgres via Prisma, deployed on one Fly.io machine. No Redis. Tests: 14 unit tests, all pass. Build: passes.

## 2. Audit and plan (shown before any change)

| Area | Score | Worst finding |
|---|---|---|
| Security | 0/4 | **P0** Stripe secret key shipped in a client component |
| Reliability | 2/4 | **P1** No timeouts on the payment and email clients |
| Performance | 2/4 | **P1** Order list runs 51 queries (N+1) |
| UX and accessibility | 3/4 | **P2** Icon-only buttons have no labels |
| Edge cases | 2/4 | **P1** Double-clicking "Place order" creates two orders |
| Scalability | n/a | One machine, sessions already in the database |
| **Total** | **9/20 (45 %)** | **Not ready: 1 P0, 5 P1, 3 P2, 2 P3** |

| Severity | Finding | Planned fix |
|---|---|---|
| P0 | `STRIPE_KEY` used in `app/checkout/Pay.tsx:12` | Move the call to a server action; you rotate the key |
| P1 | bcrypt cost 10 in `lib/auth.ts:31` | Argon2id, re-hash on next login |
| P1 | No rate limit on `/api/login` | 5 attempts per minute per IP and account, 429 with `Retry-After` |
| P1 | 51 queries on `/orders` | Prisma `include` for line items |
| P1 | Duplicate orders on double click | Disable the button and add an idempotency key on `POST /api/orders` |
| P2 | Product list rebuilt on every request | Redis cache-aside, 5 min TTL, cleared on product update |

> I need your OK before: adding a Redis host (Upstash's free tier fits your traffic in PRODREADY.md), and the Argon2id switch.

## 3. Verify (one line per change)

- Secrets: `grep -r "sk_live" .next/` finds nothing. **Rotate the old Stripe key; it shipped to browsers.**
- N+1: the order list went from 51 queries to 2 (Prisma query log).
- Redis: test log shows `MISS`, then `HIT`, then `MISS` after a product update.
- Rate limit: the 6th login attempt in a minute returns 429.
- Double submit: 10 fast clicks create one order (test in `orders.test.ts`).

## 4. Report

- **Score:** 9/20 before, 17/20 after. No P0 left.
- **Done (9):** each with its check, as above.
- **Skipped (4):** load balancing, circuit breakers, background queues (no slow jobs yet), idempotency keys (payments go through Stripe Checkout, which handles it).
- **Needs you (2):** rotate the Stripe key; confirm the backup retention.
