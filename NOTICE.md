# Third-party notices

## Impeccable

prodready 2.0 adapts ideas from Impeccable's `audit`, `harden`, `optimize`,
`adapt` and `init` playbooks. Those ideas were rewritten in prodready's own
words and extended for full-stack use:

- a project context file read on every run (`init`, `PRODREADY.md`)
- P0-P3 severity and a 0-4 score per area in a saved audit report
- accessibility, theming and responsive checks, and Core Web Vitals targets
- edge-case testing for long text, emoji, RTL, CJK, offline use, large data,
  double submits and forced errors
- the rule against leaving stubs or placeholders and calling the work done

These adaptations appear mainly in `skills/prodready/SKILL.md` and in
`skills/prodready/references/` (`init.md`, `audit.md`, `ux.md`, `harden.md`,
`performance.md`). No Impeccable files or code are included unchanged.

**Original work:** https://github.com/pbakaus/impeccable (commit 58fa66e, 2026-12-25)
**Original license:** Apache License 2.0, copy in [`LICENSES/Apache-2.0.txt`](LICENSES/Apache-2.0.txt)
**Copyright:** 2025 Paul Bakaus

prodready is not affiliated with or endorsed by Impeccable or Paul Bakaus.
