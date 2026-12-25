# performance

Measure first, change second, measure again. Report numbers before and after.

## Backend

| Item | How to find problems | Proof the fix works |
|---|---|---|
| Redis caching | Expensive reads repeated on every request | Log or test shows miss, hit, then miss after an update |
| N+1 queries | Loops that query per item; ORM lazy loading in list views | Query count for a list page before and after (ORM query log) |
| Connection pooling | A new database connection per request or per query; serverless functions with no pooler | One capped pool per process, reused; connection count under load stays below the database limit |
| Indexes | Slow query log; `EXPLAIN` shows sequential scans on large tables | `EXPLAIN` uses the index; query time before and after |
| Unbounded results | Endpoints returning every row | Cursor pagination with a server-side max page size |
| Select only needed columns | `SELECT *` or full objects for list views | Payload size before and after |
| Compression | `curl -H "Accept-Encoding: br" -I` | `content-encoding: br` (or gzip) on text responses |

**Redis cache-aside, in detail:** read the cache; on a miss, read the database
and write the cache with a TTL. On every write, delete the affected keys. Keys
look like `app:v1:product:42`, so bumping `v1` clears a whole shape. Never cache
one user's data under a key another user can hit. Wrap Redis calls so a Redis
outage falls back to the database instead of failing the request.

## Frontend

| Item | Target or check |
|---|---|
| Core Web Vitals | LCP < 2.5 s, INP < 200 ms, CLS < 0.1, measured with Lighthouse on mobile throttling, plus real-user data if available |
| Images | AVIF or WebP via `<picture>`, `srcset` and `sizes`, explicit width and height, `loading="lazy"` below the fold, `fetchpriority="high"` on the LCP image |
| JavaScript | Split by route; load maps, charts and editors on demand; remove unused dependencies (bundle analyser before and after) |
| Fonts | Subset, `font-display: swap` or `optional`, preload only the one used above the fold |
| CDN | Static assets are served through a CDN (check the `cache-control`, `age` and `x-cache` or `cf-cache-status` headers); the host's CDN is used before adding a new one |
| Caching | Hashed assets get `Cache-Control: public, max-age=31536000, immutable`; HTML does not |
| Data caching | Server data cached on the client with a stale time, and `ETag` or `stale-while-revalidate` on cacheable GETs; private data is `private` or `no-store`. Going back to a page shows data at once |
| Parallel requests | Independent calls start together (`Promise.all`, or `Promise.allSettled` when one may fail alone); the network waterfall shows overlap, not a staircase. Cap the concurrency for large batches |
| Request deduplication | Two components needing the same data cause one request: use the project's data library (TanStack Query, SWR, framework cache) or share the in-flight promise |
| Search and filters | Debounce about 300 ms; cancel stale requests with `AbortController` |
| Scroll, resize, pointer | Throttle handlers with `requestAnimationFrame` or about 100 ms, with passive listeners; prefer `IntersectionObserver` and `ResizeObserver` |
| Long lists | Virtualize once a list has hundreds of rows; DOM node count stays flat while scrolling. Check keyboard use, screen readers and find-in-page still work, or paginate instead |
| Memory leaks | Repeat a flow 10 times (open and close a page or dialog), force garbage collection, compare heap snapshots: no steady growth. Clean up listeners, timers, subscriptions and observers |
| Rendering | No layout reads and writes in loops; animate `transform` and `opacity` only |
| React re-renders | Find them with the React DevTools Profiler. First move state down, split contexts and keep props stable; then `memo`, `useMemo` or `useCallback` where the profile shows a cost. Record commit times before and after |

## Notes

- Test on a mid-range Android profile and a throttled connection, not only a
  fast laptop.
- Change one thing, repeat the same measurement, and undo it if the number
  didn't move.
- One measured win beats ten guessed ones. If profiling shows no problem, say
  so and move on.
