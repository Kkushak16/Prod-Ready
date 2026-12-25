# security

Fix security first: the other areas don't matter if the app leaks data.

## Checks and how to prove them

| Item | How to find problems | Proof the fix works |
|---|---|---|
| Password hashing | Search for `md5`, `sha1`, `sha256(`, bcrypt with cost < 10, plain storage | Test: register, log in, wrong password fails; stored hash starts `$argon2id$` |
| Secrets | `gitleaks detect` or grep for `sk_live`, `AKIA`, `-----BEGIN`, `api_key=`; grep the built bundle (`.next/`, `dist/`) | Bundle grep finds nothing; `.env` in `.gitignore`; `.env.example` holds names only |
| Authorization | List every route; check each has a server-side permission check | Tests: each role calls a forbidden route and gets 403; user A can't read user B's record by changing the id |
| SQL injection | Grep for string-built queries: `"SELECT ... " +`, template strings in `query(`, `raw(` with input | Queries use parameters; a test with `' OR 1=1 --` returns nothing extra |
| XSS | `dangerouslySetInnerHTML`, `v-html`, `innerHTML =`, unescaped template output | Input `<img src=x onerror=alert(1)>` renders as text |
| Input validation | Handlers reading `req.body` without a schema | Bad types, extra fields and oversize input get 400 |
| Uploads | Handlers that trust the file extension or the browser's `Content-Type`; no size limit; original file names kept | A renamed `.exe` or `.html` is rejected by its content (magic bytes) and an allow-list; oversize files get 413; names are random and upload times set by the server; files live outside the web root or in a private bucket, served with `nosniff` through short-lived signed links |
| Refresh tokens | Long-lived tokens that never change, or are kept in `localStorage` | Each refresh returns a new token and kills the old one; replaying an old token revokes that whole session; tokens are stored hashed on the server |
| Invite and reset links | Guessable ids, no expiry, or links that work twice | Random token (128 bits or more), stored hashed, with an expiry; marked used in the same atomic update that accepts it, so two simultaneous clicks give one success; bound to the invited email |
| HTTPS | `curl -I http://...`; `http://` URLs in code; mixed-content warnings | HTTP redirects to HTTPS with a 301 or 308; HSTS is sent; no mixed content |
| Rate limiting | Auth, reset, signup, search, AI and payment endpoints | Script exceeds the limit and gets 429 with `Retry-After` |
| Cookies and CSRF | `Set-Cookie` headers | `HttpOnly; Secure; SameSite=Lax`; state-changing forms carry a CSRF token or pass an `Origin` check when cookies authenticate; a forged cross-site POST gets 403. APIs that use only an `Authorization` header don't need it |
| Headers | `curl -I` the app | CSP, `Strict-Transport-Security`, `X-Content-Type-Options: nosniff`, `frame-ancestors` |
| Two-factor auth | Login flow has only a password; admin accounts without 2FA | TOTP or passkey enrolment works; admins can't skip it; a wrong code fails; recovery codes work once each; code attempts hit the rate limit |
| Row-level security | Supabase or Postgres tables with user data where RLS is off (`select relname from pg_class where relrowsecurity = false`) | RLS on with owner policies; a test as user A reading user B's rows returns nothing; the service key is not in the client bundle |
| Webhook signatures | Webhook handlers that parse the body before checking a signature, or compare with `==` | A forged or changed payload gets 400; a replayed old timestamp gets 400; the same event id twice is processed once |
| Least privilege | Admin or owner roles used by default; database user with superuser rights; broad cloud or CI tokens | Each role, key and token lists only the permissions it uses; a test shows a normal user gets 403 on admin actions |
| Dependencies | `npm audit --omit=dev`, `pip-audit`, `govulncheck`; `npm outdated`; no Dependabot or Renovate config | No critical or high issues left without a written reason; lockfile committed; an update bot is configured |
| SSRF | Code that fetches a URL the user supplies | Allow-list of hosts; private IP ranges blocked |

## Notes

- **Argon2id migration:** verify the old hash on login, then store a new
  Argon2id hash. Never force a mass password reset.
- **Leaked secrets:** removing a secret from code does not un-leak it. Tell the
  user to rotate it, and say where it appeared.
- **Rate-limit storage:** in-memory counters reset on deploy and don't work
  across instances. Use Redis or the database when there is more than one.
- **CSP:** start with `Content-Security-Policy-Report-Only` if the app loads
  third-party scripts, and tighten once reports are clean.
  Aim for nonces or hashes, with no `unsafe-inline` or `unsafe-eval` for scripts.
- **HSTS:** start with a short `max-age` and raise it once every page works on
  HTTPS. Add `includeSubDomains` or `preload` only when every subdomain is ready;
  it is slow to undo.
- **Refresh rotation:** two tabs can refresh at once. Allow a few seconds of
  grace, or lock the refresh, so real users aren't signed out. Rotation changes
  how sessions are stored: ask first.
- **Error responses:** never return stack traces, SQL errors or internal paths.
- **Webhooks:** verify against the raw request bytes, before JSON parsing.
  Use the provider's own library when it has one (Stripe, Razorpay, GitHub).
- **2FA and RLS change login and the database.** Ask before adding them, and
  test that existing users can still sign in.
