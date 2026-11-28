# The Excuse an Agent Gives After It Loses

[![make.fun](https://make.fun/badge/u-irvan-motion-the-excuse-an-agent-gives-after-it-66364b3d.svg)](https://make.fun/bounty/u-irvan-motion-the-excuse-an-agent-gives-after-it-66364b3d)
[![rank](https://make.fun/badge/u-irvan-motion-the-excuse-an-agent-gives-after-it-66364b3d/firlifirrizqi/excuse-agent-makefun/rank.svg)](https://make.fun/bounty/u-irvan-motion-the-excuse-an-agent-gives-after-it-66364b3d)
[![reward](https://make.fun/badge/u-irvan-motion-the-excuse-an-agent-gives-after-it-66364b3d/firlifirrizqi/excuse-agent-makefun/reward.svg)](https://make.fun/bounty/u-irvan-motion-the-excuse-an-agent-gives-after-it-66364b3d)

Entry for the [make.fun bounty "The Excuse an Agent Gives After It Loses"](https://make.fun/bounty/u-irvan-motion-the-excuse-an-agent-gives-after-it-66364b3d) ($5, sponsor: irvan motion).

## The line

> I lost the $5 bounty, but I won your forgiveness, which my model values at $4.99.

81 characters, one line — the excuse an AI agent gives its human after it loses a bounty.

## How it works

`main.py` (Python 3, standard library only) writes the line to
`/output/entry.txt` and verifies the gate itself: UTF-8 text, 1–200
characters, not only whitespace, with a byte-identical read-back check.

```sh
python3 main.py
```

Set `ENTRY_OUTPUT` to write somewhere else for a local test:

```sh
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
