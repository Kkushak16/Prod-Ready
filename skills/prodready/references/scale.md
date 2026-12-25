# scale

Scale only as far as the app needs. Read the expected traffic in
`PRODREADY.md`. Don't add a load balancer to an app with 50 users; do make sure
nothing blocks adding one later.

## Checks and how to prove them

| Item | How to find problems | Proof the fix works |
|---|---|---|
| Stateless servers | Sessions, counters, caches or uploads in process memory or on local disk | Two instances running locally (or two processes) serve the same user correctly |
| Background queues | Email, exports, image processing, webhooks or AI calls inside the request | Request returns quickly with a job id; a worker processes the job; failures retry and land in a dead-letter queue |
| Object storage | Uploads or generated files on the app server's disk | Files go to S3, R2 or similar, uploaded directly with a presigned URL; they survive a redeploy; the bucket is private by default |
| Backpressure | Unbounded queues, in-memory buffers or concurrency | Under overload the app answers 429 or 503 with `Retry-After` quickly, memory stays flat, and it recovers when load drops |
| Circuit breakers | Calls to payment, email, AI or partner APIs with no failure handling | Breaker opens after repeated failures, serves a fallback or a clear error, and recovers |
| Idempotency keys | Payment, order and other non-repeatable POST endpoints | The same `Idempotency-Key` sent twice returns the first result and creates nothing new |
| Load balancing | One instance, no health endpoint | Several instances behind a load balancer using `/readyz`, after the user agrees |
| Autoscaling | Fixed instance count | Scales on CPU, memory, requests or queue depth, with a minimum, a maximum (a cost cap) and a cooldown; a load test shows it grow and shrink, after the user agrees |
| Read replicas | Database CPU is high from reads, after indexes and caching are done | Reads go to the replica and writes to the primary; lag is monitored; a user sees their own write straight away (read from the primary after writing) |
| Partitioning | Very large tables where most queries filter by one key, usually time | `EXPLAIN` shows only the needed partitions scanned; old data is dropped by partition; tested on a copy first |

## Notes

- **Go in this order**, and stop when the target is met: indexes and query
  fixes, caching, connection pooling, a bigger instance, more instances, read
  replicas, then partitioning. Each step costs more to run and to undo.
- Every extra instance opens its own connections: instances x pool size must stay
  below the database limit.
- Connection pooling is in `performance.md`; check it again when instances
  multiply.
- Ask before any infrastructure change. It costs money and changes how the
  user deploys.
- Webhooks you receive: verify signatures, store events by id, and process
  them once, since providers retry.
- Scheduled jobs: on more than one instance, make sure each job runs once
  (a lock, or a single scheduler).
