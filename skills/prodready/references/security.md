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
| Uploads | Upload handlers without type and size limits | Wrong type and oversize files are rejected; files are stored outside the web root or in object storage |
| Rate limiting | Auth, reset, signup, search, AI and payment endpoints | Script exceeds the limit and gets 429 with `Retry-After` |
| Cookies and CSRF | `Set-Cookie` headers | `HttpOnly; Secure; SameSite=Lax`; state-changing forms carry a CSRF token if cookies are cross-site |
| Headers | `curl -I` the app | CSP, `Strict-Transport-Security`, `X-Content-Type-Options: nosniff`, `frame-ancestors` |
| Dependencies | `npm audit --omit=dev`, `pip-audit`, `govulncheck` | No critical or high issues left without a written reason |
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
- **Error responses:** never return stack traces, SQL errors or internal paths.
