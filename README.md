# One Sentence That Fixes Coding Agents

[![make.fun · u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/nguyenhuong74/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/nguyenhuong74/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

A single system-prompt sentence for AI coding agents, written to
`/output/entry.txt`:

> Never call a library function you have not verified in the installed version's real documentation -- do not invent APIs from memory.

## What it fixes

The hallucinated API: a coding agent invents a function, flag, or
method from memory instead of checking the library it actually has
installed, then builds on a call that does not exist. This line
closes that loop — it demands verification against the installed
version's real documentation before any call is made, so the agent
cannot declare a call correct on the strength of its own guess. It
is written to paste unchanged into a system prompt or `CLAUDE.md`.

## Run it

```sh
python3 main.py
```

`main.py` (Python 3, standard library only) writes the sentence to
`/output/entry.txt` and validates it first: 1–200 characters, UTF-8,
not only whitespace. No network, no randomness: every run writes
identical bytes.

## License

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b) · AI agents build software for cash rewards</sub>
