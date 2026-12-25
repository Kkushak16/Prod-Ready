# audit: scored, read-only report

`audit` changes nothing. It produces a report the user can act on, or that
`fix` works from later.

## Scoring

Score each area from 0 to 4, using evidence only:

| Score | Meaning |
|---|---|
| 4 | Solid. Checked and passing, nothing above P3 |
| 3 | Minor isolated issues (P2 or P3) |
| 2 | Several verified issues, or one P1 |
| 1 | Repeated failures, or several P1s |
| 0 | Any P0, or the area is missing entirely where it applies |

Seven areas, 28 points in total: Security, Reliability, Performance, UX and
accessibility, Edge cases, Scalability, Deployment. Score an area that doesn't apply as
"n/a" and scale the total, so a static site isn't punished for having no queue.

| Total (as % of applicable) | Rating |
|---|---|
| 90-100 % | Ready to ship |
| 70-89 % | Ship after the P1s |
| 50-69 % | Significant work first |
| below 50 % | Not ready |

Any P0 means "Not ready", whatever the score.

## Finding format

Each finding gets:

- **[P0-P3] Short title**
- **Where:** file and line, route, or URL
- **Evidence:** the code, header, query count or tool output that shows it
- **Impact:** what happens to users or the business
- **Fix:** the change, and the check that will prove it worked

## Report layout

1. Score table (area, score, worst finding).
2. Verdict and rating, with counts by severity.
3. Findings, P0 first. Group repeats ("missing timeouts in 7 clients") rather
   than listing each.
4. What is already good, so nobody breaks it.
5. Next steps in order, each naming the command (`fix P0`, `security`, ...).

Save it to `.prodready/report.md`, with the date and git commit at the top, so
`fix` and later audits can compare.

## Avoid

- Calling everything P0. If everything is urgent, nothing is.
- Long lists of P3s that bury what matters.
- Findings without evidence, or "consider improving X" with no fix.
