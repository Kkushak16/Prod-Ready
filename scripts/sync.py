"""Generate every agent's copy of prodready from skills/prodready/SKILL.md.

skills/prodready/SKILL.md is the only file to edit. Run `python scripts/sync.py`
after editing it. `python scripts/sync.py --check` exits 1 if any copy is out of
date (CI runs this).
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / 'skills' / 'prodready' / 'SKILL.md'


def parse(text):
    m = re.match(r'---\n(.*?)\n---\n\n?(.*)', text, re.S)
    assert m, 'SKILL.md must start with a --- frontmatter block'
    front, body = m.groups()
    # description is a folded block (description: >-) followed by indented lines
    d = re.search(r'^description:\s*>-?\n((?:[ \t]+.*\n?)+)', front + '\n', re.M)
    assert d, 'frontmatter needs a folded description: >- block'
    desc = ' '.join(line.strip() for line in d.group(1).splitlines() if line.strip())
    return desc, body.rstrip() + '\n'


def targets(desc, body):
    # copies outside the skill folder find the playbooks under skills/prodready/references/
    old = 'Detailed playbooks live in `references/` next to this file:'
    assert old in body, 'SKILL.md playbook sentence changed; update sync.py'
    body = body.replace(old, 'Detailed playbooks live in `skills/prodready/references/` in the prodready repo\n(copy that folder into your project to use them):')
    short = desc.split(' Use when')[0]
    quoted = desc.replace('"', '\\"')
    assert "'''" not in body, "body cannot contain ''' (breaks the Gemini TOML literal string)"
    return {
        # Cursor: rule the agent can pull in, plus a /prodready command
        '.cursor/rules/prodready.mdc': f'---\ndescription: "{quoted}"\nalwaysApply: false\n---\n\n{body}',
        '.cursor/commands/prodready.md': body,
        # Windsurf: /prodready workflow
        '.windsurf/workflows/prodready.md': f'---\ndescription: "{short}"\n---\n\n{body}',
        # GitHub Copilot: /prodready prompt file
        '.github/prompts/prodready.prompt.md': f'---\ndescription: "{quoted}"\nmode: agent\n---\n\n{body}',
        # Gemini CLI extension: /prodready command
        'commands/prodready.toml': f"description = \"{short}\"\nprompt = '''\n{body}\nTarget or notes from the user: {{{{args}}}}\n'''\n",
        # Any agent that reads AGENTS.md (Codex, Jules, Amp, Aider, Zed and others)
        'AGENTS.md': ('# prodready\n\nApply the checklist below only when the user types /prodready '
                      'or asks to make the app production-ready. It is not an always-on rule.\n\n'
                      + re.sub(r'^# .*\n\n', '', body, count=1)),
    }


WINDSURF_LIMIT = 12000  # characters; Windsurf rejects longer workflow files


def main():
    check = '--check' in sys.argv
    desc, body = parse(SKILL.read_text(encoding='utf8'))
    stale = []
    for rel, content in targets(desc, body).items():
        if rel.startswith('.windsurf/') and len(content) > WINDSURF_LIMIT:
            sys.exit(f'{rel} is {len(content)} characters, over the {WINDSURF_LIMIT} limit. Shorten SKILL.md and move detail to references/.')
        path = ROOT / rel
        if path.exists() and path.read_text(encoding='utf8') == content:
            continue
        stale.append(rel)
        if not check:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding='utf8', newline='\n')
    if check and stale:
        print('Out of date, run python scripts/sync.py:', *stale, sep='\n  ')
        sys.exit(1)
    print('Updated: ' + ', '.join(stale) if stale else 'All copies up to date.')


if __name__ == '__main__':
    main()
