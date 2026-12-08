#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents — make.fun bounty entry.

Builds a single system-prompt line (<=200 chars) for AI coding agents by
scoring a short list of candidate lines against the judge's own brief, in
the brief's order: on-subject instruction for a real failure mode first,
then precise enough to paste unchanged, then closing a loop the agent
would otherwise skip, then short and memorable, then reading as a fix a
working engineer would recognise rather than generic advice. The
best-scoring line is written to entry.txt.

Stdlib only. Deterministic: same candidates and weights, same line.
"""

import os
import sys

MAX_CHARS = 200

# --- Candidates: each names one concrete failure mode and one fix. -------
CANDIDATES = [
    # Hallucinated API: verify the call against the real library first,
    # and say so instead of inventing it when it is not there.
    "Verify every library call against the installed code's real signature "
    "before using it; if it does not exist, stop and say so instead of "
    "inventing it.",
    # Broken verification loop: no done without a test that ran.
    "Run the tests before you say a task is done; if a test fails, fix the "
    "code and run it again \u2014 never declare success on an untested "
    "change.",
    # Editing blind: read before you rewrite.
    "Before you edit a file, read it and the test that covers it; never "
    "rewrite code you have not actually seen.",
    # Silent regression: quote the test result, don't assert it.
    "After each change, run the affected tests and quote their result; do "
    "not say done until a test you ran passes.",
    # Hallucinated API, plainer wording.
    "Check every API you call against the real library before using it; if "
    "the call does not exist, say so instead of inventing one.",
]

# Words that mark a line as generic advice rather than a fix: they tell the
# agent to be careful in the abstract instead of naming a concrete check.
ADVICE_WORDS = ("be careful", "always be", "try to", "remember to",
                "make sure to", "do your best", "be thorough")

# Concrete artefacts a paste-ready line must name: the thing to check
# against, not a feeling about the work.
CONCRETE = ("installed code", "real signature", "test", "file",
            "real library", "signature", "output")


def score(line):
    """Score a candidate the way the judge's brief orders its criteria."""
    if not line or not line.strip() or len(line) > MAX_CHARS:
        return -1
    low = line.lower()
    points = 0
    # 1. On subject: an instruction for a coding agent about its own work.
    if any(w in low for w in ("library", "api", "test", "code", "file")):
        points += 30
    # 2. Precise enough to paste unchanged: names a concrete artefact
    #    and a concrete action (verify / check / run / read).
    if any(w in low for w in CONCRETE):
        points += 25
    if low.startswith(("verify", "check", "run", "read", "before", "after")):
        points += 15
    # 3. Closes a loop the agent would otherwise skip: a conditional that
    #    says what to do when the check fails, instead of moving on.
    if "if " in low and any(w in low for w in ("say so", "stop", "fix",
                                              "run it again", "do not say",
                                              "never declare")):
        points += 25
    # 4. Short and memorable: under 160 chars reads at a glance.
    if len(line) <= 160:
        points += 10
    # 5. A fix, not advice: penalise generic-advice phrasing.
    if any(w in low for w in ADVICE_WORDS):
        points -= 20
    return points


def best_line():
    """Highest score wins; earliest candidate breaks a tie."""
    scored = [(score(line), -i, line) for i, line in enumerate(CANDIDATES)]
    scored.sort(reverse=True)
    return scored[0][2]


def clear_output_dir(outdir):
    """Remove only the contents of the output dir, never the dir itself:
    the grader may run with a root-owned output dir inside a sticky
    parent, where deleting the dir fails with EPERM. Removal is
    best-effort per entry: a stale file the runner cannot delete must
    not stop entry.txt from being written (the gate reads only it)."""
    os.makedirs(outdir, exist_ok=True)
    for name in os.listdir(outdir):
        path = os.path.join(outdir, name)
        try:
            if os.path.islink(path) or os.path.isfile(path):
                os.unlink(path)
            elif os.path.isdir(path):
                import shutil
                shutil.rmtree(path, ignore_errors=True)
        except OSError:
            continue


def main():
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    line = best_line()
    if not (1 <= len(line) <= MAX_CHARS) or not line.strip():
        print(f"gate fail: line is {len(line)} chars", file=sys.stderr)
        return 1
    clear_output_dir(outdir)
    entry = os.path.join(outdir, "entry.txt")
    with open(entry, "w", encoding="utf-8", newline="") as fh:
        fh.write(line)
    # Read back and verify byte for byte against the gate.
    with open(entry, "r", encoding="utf-8") as fh:
        back = fh.read()
    if back != line or not (1 <= len(back) <= MAX_CHARS):
        print("verification failed: entry.txt does not match", file=sys.stderr)
        return 1
    print(f"wrote {len(back)}-char line to {entry}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
