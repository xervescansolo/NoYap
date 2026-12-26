# NoYap v2 — by nyxora_xd

**AI agent skill: no yapping. Better accuracy. Better output. Less tokens. Only work.**

Most agents waste your tokens announcing, praising, recapping, guessing, and
rebuilding. NoYap is a hard operating mode that fixes all five:

| Problem | NoYap rule |
|---|---|
| "Great question! Let me..." filler | Banned phrases, deliverable first, ≤3-line replies |
| Guessing bugs/APIs/paths | Read actual file/error/log first, never guess |
| Shotgun fixes, guessing loops | One hypothesis → smallest fix → one test; 2 fails = stop + report |
| "Done!" but broken | Verify like the user; built ≠ tested ≠ shipped, say which |
| Fake/rounded numbers | Exact counts/sizes/% from tool output only |
| Touching stuff you didn't ask | Scope lock; preserve config/data/secrets |
| Token drain | 1 agent, grep > full reads, diffs > re-pastes, batch calls |
| Mockup richer than build | Preview = promise; label not-yet features |

## Install

**AI agents: start here.** One command, no dependencies (Python 3 stdlib):

```bash
python3 install.py            # auto-detect skill folders, install to all found
python3 install.py <dir>      # install into <dir>/no-yap
python3 install.py --dry-run  # preview targets, copy nothing
```

Auto-detect checks: `~/.muse/skills`, `~/.config/claude/skills`,
`~/.codex/skills`, `~/.agents/skills`, `./skills`, `./.muse/skills`.
Then tell your agent: **"use the no-yap skill"** — or load `SKILL.md`
into its system prompt / rules file. Works with any agent that reads
markdown skills or instructions (Claude, Codex, Cursor, custom agents).

## How it works

`SKILL.md` is the brain: 5 sections agents follow every task —

1. **No yap** — banned filler, reply formats, length/language matching.
2. **Accuracy protocol** — read source first, scope lock, one-fix-one-test,
   fix-the-class, verify-like-the-user, exact numbers, own mistakes in 1 line.
3. **Token economy** — grep before reading, head/tail logs, batch tool calls
   and approvals, incremental builds, flag big costs before spending.
4. **Questions & blockers** — ask once only when it changes outcome;
   exact blocker + what unblocks it; never ask for secrets in chat.
5. **Silent checklist** — 6 boxes checked before every reply.

Plus good/bad examples so agents copy the right shape instantly.

## Tools (Python + JS, zero dependencies)

Lint a draft reply for yap before sending, estimate tokens:

```bash
python3 scripts/noyap.py lint "Great question! Let me help, hope this helps."
# {'words': 8, 'filler_hits': [...3 hits...], 'yap_score': 6, 'verdict': 'CUT'}

python3 scripts/noyap.py lint "Done: build green. Test: installed."
# {'words': 6, 'filler_hits': [], 'yap_score': 0, 'verdict': 'OK'}

python3 scripts/noyap.py tokens "your text here"
node scripts/noyap.js lint "your draft"
node scripts/noyap.js tokens "your text"
```

Rule: cut drafts until `yap_score ≤ 2`.

## Files

```
no-yap-skill/
├── SKILL.md            # the skill (load this)
├── install.py          # one-command installer for agents
├── README.md           # this file
├── LICENSE             # GPL-3.0, © 2026 Nyxora (nyxora_xd)
├── scripts/
│   ├── noyap.py        # yap lint + token estimate (Python)
│   └── noyap.js        # yap lint + token estimate (Node)
└── tests/
    └── test_noyap.py   # python3 tests/test_noyap.py
```

## Licence & credit

GPL-3.0 — free to use, copy, modify, redistribute. Conditions: keep the
copyright, licence, and **nyxora_xd** credit notices in all copies;
modified versions stay open source under GPL-3.0 and must mark changes.
Nobody may claim this work as their own. See `LICENSE`.

Created by **Nyxora (nyxora_xd)** — https://nyxora-xd.vercel.app
