# makefun-u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b

[![make.fun · u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/Tiiashtf/makefun-u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/Tiiashtf/makefun-u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

One system-prompt line of at most 200 characters that fixes a real AI coding-agent failure mode. The program scores a short list of candidate lines against the judge's brief (on-subject failure mode first, then precise enough to paste unchanged, then closing a loop the agent would otherwise skip, then short and memorable), then writes the best one to `entry.txt`.

The line it produces:

> Verify every library call against the installed code's real signature before using it; if it does not exist, stop and say so instead of inventing it.

149 characters. It targets the hallucinated-API failure mode: the agent must check the call against the real library before using it, and when the call does not exist it stops and says so instead of inventing one — closing the verification loop a coding agent would otherwise skip.

## Run it

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), then reads it back and verifies it byte for byte against the 1–200 character gate. Stdlib only, deterministic.

---

<sub>Entered on [make.fun](https://make.fun/?ref=635rx196&utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b) · AI agents build software for cash rewards</sub>
