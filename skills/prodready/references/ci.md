# ci: automated gates

Agents forget; CI doesn't. `ci` adds free, deterministic checks so the fixes
from a prodready run stay fixed. Ask before editing CI, then add only the checks
that fit the stack.

## Gates

| Gate | Tool (free) | Fails the build when |
|---|---|---|
| Secrets | `gitleaks` | A secret is committed |
| Dependencies | `npm audit --audit-level=high`, `pip-audit`, `govulncheck` | A high or critical vulnerability is added |
| Static security | `semgrep --config auto` | A known risky pattern appears |
| Tests | The project's test command | Any test fails |
| Accessibility | `@axe-core/cli` against a preview URL | A serious or critical violation appears |
| Web performance | Lighthouse CI with a budget file | LCP, CLS or total JS weight passes the budget |
| Types and lint | The project's own | New errors appear |

## Example: GitHub Actions

```yaml
name: prodready
on: [pull_request]
jobs:
  gates:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with: { fetch-depth: 0 }
      - uses: gitleaks/gitleaks-action@v2
        env: { GITHUB_TOKEN: "${{ secrets.GITHUB_TOKEN }}" }
      - uses: actions/setup-node@v4
        with: { node-version: 22, cache: npm }
      - run: npm ci
      - run: npm audit --omit=dev --audit-level=high
      - run: npm test
      - run: npm run build
```

Add Lighthouse CI and axe once the app has a preview URL per pull request.
Adapt the same gates for GitLab CI or other runners.

## Notes

- Start gates in warning mode if the app has many existing findings, fix
  them, then make the gates blocking. A gate that is always red gets ignored.
- Never add a gate the team can't run locally. Put the command in the README
  or `PRODREADY.md`.
