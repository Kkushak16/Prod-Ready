# scale

Scale only as far as the app needs. Read the expected traffic in
`PRODREADY.md`. Don't add a load balancer to an app with 50 users; do make sure
nothing blocks adding one later.

## Checks and how to prove them

| Item | How to find problems | Proof the fix works |
|---|---|---|
| Stateless servers | Sessions, counters, caches or uploads in process memory or on local disk | Two instances running locally (or two processes) serve the same user correctly |
| Background queues | Email, exports, image processing, webhooks or AI calls inside the request | Request returns quickly with a job id; a worker processes the job; failures retry and land in a dead-letter queue |
| Circuit breakers | Calls to payment, email, AI or partner APIs with no failure handling | Breaker opens after repeated failures, serves a fallback or a clear error, and recovers |
| Idempotency keys | Payment, order and other non-repeatable POST endpoints | The same `Idempotency-Key` sent twice returns the first result and creates nothing new |
| Database connections | Each instance opens unlimited connections | A pool with a cap; a pooler such as PgBouncer when instances multiply |
| Load balancing | One instance, no health endpoint | Several instances behind a load balancer using `/readyz`, after the user agrees |
| Horizontal scaling | Fixed instance count | Autoscaling on CPU or queue depth, after the user agrees |

## Notes

- Ask before any infrastructure change. It costs money and changes how the
  user deploys.
- Webhooks you receive: verify signatures, store events by id, and process
  them once, since providers retry.
- Scheduled jobs: on more than one instance, make sure each job runs once
  (a lock, or a single scheduler).
