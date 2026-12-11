#!/usr/bin/env python3
"""Check this repository before a release: every manifest parses and agrees with the others, every skill follows the
Agent Skills specification, and no file name or cache that a directory scanner refuses is published.

    python tools/validate_repo.py        # exit 0 when clean, 1 with a list of problems
    python tools/validate_repo.py --help # this text

Python 3.9+ standard library only.
"""
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MANIFESTS = ["server.json", "mcp.json", "plugin.json", ".claude-plugin/plugin.json", ".claude-plugin/marketplace.json",
             ".cursor-plugin/plugin.json", ".agents/plugins/marketplace.json", "gemini-extension.json"]
SKILL_NAME = re.compile(r"^(?!.*--)[a-z0-9](?:[a-z0-9-]{0,62}[a-z0-9])?$")
REGISTRY_NAME = re.compile(r"^[a-zA-Z0-9.-]+/[a-zA-Z0-9._-]+$")
SECRET_WORDS = ("credentials", "secrets", "tokens", "service-account", "auth", "cookies")
SECRET_EXT = (".json", ".yaml", ".yml", ".ini", ".txt", ".db", ".sqlite", ".sqlite3")
problems = []


def problem(msg):
    problems.append(msg)


def files():
    try:
        out = subprocess.run(["git", "-C", ROOT, "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
                             capture_output=True, timeout=30)
        if out.returncode == 0:
            return sorted(f.decode() for f in out.stdout.split(b"\0") if f)
    except OSError:
        pass
    found = []
    for dp, dns, fns in os.walk(ROOT):
        dns[:] = [d for d in dns if d != ".git"]
        found += [os.path.relpath(os.path.join(dp, f), ROOT).replace(os.sep, "/") for f in fns]
    return sorted(found)


def load(rel):
    try:
        with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
            return json.load(fh)
    except FileNotFoundError:
        problem(f"{rel}: missing")
    except ValueError as e:
        problem(f"{rel}: not valid JSON ({e})")
    return None


def frontmatter(path):
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n(.*)$", text, re.S)
    if not m:
        return None, ""
    out = {}
    for line in m.group(1).splitlines():
        km = re.match(r"^([A-Za-z][A-Za-z0-9_-]*):\s*(.*)$", line)
        if km and km.group(2):
            v = km.group(2).strip()
            if v.startswith('"'):
                try:
                    v = json.loads(v)
                except ValueError:
                    pass
            elif v.startswith("'") and v.endswith("'"):
                v = v[1:-1].replace("''", "'")
            out[km.group(1)] = v
    return out, m.group(2)


def main():
    if any(a in ("-h", "--help") for a in sys.argv[1:]):
        print(__doc__.strip())
        return 0
    docs = {rel: load(rel) for rel in MANIFESTS}
    names = {rel: d.get("name") for rel, d in docs.items()
             if d and rel in ("plugin.json", ".claude-plugin/plugin.json", ".cursor-plugin/plugin.json",
                              "gemini-extension.json")}
    if len(set(names.values())) > 1:
        problem(f"plugin names differ: {names}")
    versions = {rel: d.get("version") for rel, d in docs.items() if d and "version" in d}
    if len(set(versions.values())) > 1:
        problem(f"versions differ: {versions}")
    srv = docs.get("server.json") or {}
    if srv:
        if not REGISTRY_NAME.match(srv.get("name", "")):
            problem("server.json: name does not match the registry pattern")
        if not 1 <= len(srv.get("description", "")) <= 100:
            problem("server.json: description must be 1 to 100 characters")
    ui = (((docs.get("plugin.json") or {}).get("extensions") or {}).get("com.openai") or {}).get("interface") or {}
    for f in ("displayName", "shortDescription"):
        if f in ui and len(ui[f]) > 30:
            problem(f"plugin.json: interface.{f} is over 30 characters")
    all_files = files()
    if ".mcp.json" in all_files:
        problem(".mcp.json at the root: keep mcp.json only")
    for rel in all_files:
        parts = rel.split("/")
        low = parts[-1].lower()
        if "__pycache__" in parts or low.endswith(".pyc") or low in (".ds_store", "thumbs.db"):
            problem(f"{rel}: cache or OS file")
        if low.startswith(".env") or low.endswith((".pem", ".key")) or low in (".npmrc", "id_rsa") or ".codex" in parts \
                or (low.endswith(SECRET_EXT) and any(w in low for w in SECRET_WORDS)):
            problem(f"{rel}: a file name download servers refuse")
    skills_dir = os.path.join(ROOT, "skills")
    count = 0
    for name in sorted(os.listdir(skills_dir)) if os.path.isdir(skills_dir) else []:
        md = os.path.join(skills_dir, name, "SKILL.md")
        if not os.path.isfile(md):
            continue
        count += 1
        fm, body = frontmatter(md)
        if fm is None:
            problem(f"skills/{name}/SKILL.md: no frontmatter")
            continue
        if fm.get("name") != name or not SKILL_NAME.match(name):
            problem(f"skills/{name}: name must equal the folder and be lowercase letters, digits and single hyphens")
        if not 1 <= len(fm.get("description", "")) <= 1024:
            problem(f"skills/{name}: description must be 1 to 1024 characters")
        if "compatibility" in fm and not 1 <= len(fm["compatibility"]) <= 500:
            problem(f"skills/{name}: compatibility must be 1 to 500 characters")
        if body.count("\n") > 500:
            problem(f"skills/{name}: SKILL.md is over 500 lines")
        if re.search(r"\bTODO\b", body):
            problem(f"skills/{name}: unfinished text (TODO)")
    for p in problems:
        print("PROBLEM", p)
    print(f"{len(MANIFESTS)} manifests, {count} skills, {len(all_files)} files checked: "
          f"{'ok' if not problems else str(len(problems)) + ' problem(s)'}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
