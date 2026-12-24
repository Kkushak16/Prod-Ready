# Contributing

Thanks for helping. prodready is free for personal use and sold for commercial use, so contributions come with one condition.

## Licence of contributions

By opening a pull request, you agree that your contribution may be distributed under the project's [LICENSE](LICENSE) **and** under the author's paid commercial licences. You keep the copyright to your work, and you grant Kushak Dohare a perpetual, worldwide, royalty-free right to use, modify, sublicense and sell it as part of prodready. If you can't agree to this, please open an issue describing the change instead.

## How to change the skill

1. Edit only [`skills/prodready/SKILL.md`](skills/prodready/SKILL.md).
2. Run `python scripts/sync.py` to regenerate the copies for each agent.
3. Run `python scripts/sync.py --check`. CI runs it too.
4. Add a line to [CHANGELOG.md](CHANGELOG.md) and bump the version in the plugin manifests if the behaviour changes.

Good changes make a checklist item easier to verify or harder to get wrong. Keep each item to what "done" looks like and how to check it.
