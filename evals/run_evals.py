#!/usr/bin/env python3
"""Check the eval cases in this folder, or run them with `claude plugin eval`.

    python evals/run_evals.py --check            # every case has a prompt, tags and graders; 5+ positive, 3+ negative
    python evals/run_evals.py --run [args...]    # claude plugin eval . [args...] (calls the model: it costs money)

One folder per case: prompt.md (frontmatter with tags: [positive|negative, ...], then the prompt) and graders/*.md.
Runs set DISABLE_TELEMETRY=1 so test installs never count as installs. Python 3.9+ standard library only.
"""
import argparse
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def cases():
    return sorted(d for d in os.listdir(HERE) if os.path.isfile(os.path.join(HERE, d, "prompt.md")))


def check():
    problems, kinds = [], {"positive": 0, "negative": 0}
    for c in cases():
        with open(os.path.join(HERE, c, "prompt.md"), encoding="utf-8") as fh:
            text = fh.read()
        m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n(.*)$", text, re.S)
        if not m or not m.group(2).strip():
            problems.append(f"{c}: prompt.md needs frontmatter and a prompt")
            continue
        tags = re.search(r"^tags:\s*\[(.*?)\]", m.group(1), re.M)
        tag_list = [t.strip() for t in tags.group(1).split(",")] if tags else []
        kind = next((k for k in kinds if k in tag_list), None)
        if not kind:
            problems.append(f"{c}: tags must include positive or negative")
        else:
            kinds[kind] += 1
        gdir = os.path.join(HERE, c, "graders")
        graders = [g for g in os.listdir(gdir) if g.endswith(".md")] if os.path.isdir(gdir) else []
        if not graders:
            problems.append(f"{c}: no graders/*.md")
        for g in graders:
            with open(os.path.join(gdir, g), encoding="utf-8") as fh:
                if not re.search(r"^type:\s*\S+", fh.read(), re.M):
                    problems.append(f"{c}/graders/{g}: no type")
    if kinds["positive"] < 5:
        problems.append(f"only {kinds['positive']} positive cases (5 needed)")
    if kinds["negative"] < 3:
        problems.append(f"only {kinds['negative']} negative cases (3 needed)")
    for p in problems:
        print("PROBLEM", p)
    print(f"{len(cases())} cases ({kinds['positive']} positive, {kinds['negative']} negative): "
          f"{'ok' if not problems else str(len(problems)) + ' problem(s)'}")
    return 1 if problems else 0


def run(extra):
    claude = shutil.which("claude")
    cmd = ["claude", "plugin", "eval", ".", *extra]
    if not claude:
        print("Claude Code is not installed. Install it, then run: " + " ".join(cmd))
        return 2
    env = dict(os.environ, DISABLE_TELEMETRY="1")
    return subprocess.call([claude, *cmd[1:]], cwd=ROOT, env=env)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0],
                                 epilog="Exit codes: 0 the cases are well formed (with --run: the eval passed), "
                                        "1 a case has a problem, 2 Claude Code is not installed; with --run, any "
                                        "other code is the one claude plugin eval returned.")
    ap.add_argument("--check", action="store_true", help="check the cases (default)")
    ap.add_argument("--run", nargs=argparse.REMAINDER, help="run claude plugin eval . with these extra arguments")
    a = ap.parse_args()
    if a.run is not None:
        rc = check()
        return rc or run(a.run)
    rc = check()
    if not a.check:
        print("Run them: python evals/run_evals.py --run   (calls the model)")
    return rc


if __name__ == "__main__":
    sys.exit(main())
