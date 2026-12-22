#!/usr/bin/env python3
"""The scenario manifests (`scenario.toml`) of this repository, for CI and for people.

  scripts/scenarios.py list [--cadence C] [--have NEEDS] [--dev]   scenario dirs, one per line
  scripts/scenarios.py check DIR                                   run DIR's check commands
  scripts/scenarios.py dev-checks DIR                              DIR's `jk dev` API checks
  scripts/scenarios.py lint                                        manifests, README, agent files and JumpKick pins agree

A manifest:

  cadence    = "nightly"            # pr | nightly | weekly | manual — the slowest CI that runs it
  needs      = ["docker"]           # docker, android-sdk, graalvm, idle-host (network is assumed)
  check      = ["jk build", "jk guard"]
  dev        = true                 # also run under `jk dev` by jk's example-dev-smoke.sh
  dev-checks = ["/api/hello=hello"] # paths fetched through the first front door, with expected text
  refused    = "…"                  # a jk that refuses the scenario on purpose says this: counted
                                    # as refused as documented, not as failed

`list --cadence nightly` selects every scenario a nightly runs: pr and nightly. `--have docker`
admits scenarios whose needs are all available. Python 3.11+, standard library only.
"""
import argparse
import pathlib
import re
import subprocess
import sys
import tomllib

ROOT = pathlib.Path(__file__).resolve().parent.parent
CADENCES = ["pr", "nightly", "weekly", "manual"]
NEEDS = {"docker", "android-sdk", "graalvm", "idle-host"}
KEYS = {"cadence", "needs", "check", "dev", "dev-checks", "refused"}


VERSION = re.compile(r"\d+(?:\.\d+)+(?:[.-][A-Za-z0-9]+)*")
SKIP_DIRS = {"node_modules", "target", "checkout", ".git"}


def pinned_versions(d):
    """Every dependency or tool version the scenario's manifests pin (not the project's own)."""
    found = set()

    def walk(value, top):
        if isinstance(value, dict):
            for k, v in value.items():
                if top and k == "version":
                    continue  # the project's own version names its artifacts, and moves with it
                walk(v, False)
        elif isinstance(value, list):
            for v in value:
                walk(v, False)
        elif isinstance(value, str):
            tail = value.rsplit(":", 1)[-1] if value.count(":") >= 2 else value
            if VERSION.fullmatch(tail):
                found.add(tail)

    for manifest in d.rglob("jk.toml"):
        if SKIP_DIRS & set(manifest.relative_to(d).parts):
            continue
        with manifest.open("rb") as f:
            walk(tomllib.load(f), True)
    return found


def manifests():
    for path in sorted(ROOT.glob("**/scenario.toml")):
        if any(part in {"node_modules", "target", "checkout"} for part in path.parts):
            continue
        yield path.parent, load(path)


def load(path):
    with path.open("rb") as f:
        data = tomllib.load(f)
    unknown = set(data) - KEYS
    if unknown:
        raise SystemExit(f"{path}: unknown keys {sorted(unknown)}")
    if data.get("cadence") not in CADENCES:
        raise SystemExit(f"{path}: cadence must be one of {CADENCES}")
    bad = set(data.get("needs", [])) - NEEDS
    if bad:
        raise SystemExit(f"{path}: unknown needs {sorted(bad)}; known: {sorted(NEEDS)}")
    if not data.get("check"):
        raise SystemExit(f"{path}: check names no command")
    if "refused" in data and not (isinstance(data["refused"], str) and data["refused"].strip()):
        raise SystemExit(f"{path}: refused must be the text jk's refusal says")
    if data.get("dev-checks") and not data.get("dev"):
        raise SystemExit(f"{path}: dev-checks without dev = true")
    return data


def rel(d):
    return d.relative_to(ROOT).as_posix()


def cmd_list(args):
    ceiling = CADENCES.index(args.cadence)
    have = set(filter(None, (args.have or "").split(",")))
    for d, m in manifests():
        if CADENCES.index(m["cadence"]) > ceiling:
            continue
        if not set(m.get("needs", [])) <= have:
            continue
        if args.dev and not m.get("dev"):
            continue
        print(rel(d))


def cmd_check(args):
    d = (ROOT / args.dir).resolve()
    m = load(d / "scenario.toml")
    refused = m.get("refused")
    for command in m["check"]:
        print(f"== {rel(d)}: {command}", flush=True)
        if not refused:
            code, said = subprocess.run(["bash", "-c", command], cwd=d).returncode, ""
        else:
            # Shown as it runs, and kept, to tell a documented refusal from a failure.
            p = subprocess.Popen(["bash", "-c", command], cwd=d, stdout=subprocess.PIPE,
                                 stderr=subprocess.STDOUT, text=True, errors="replace")
            lines = []
            for line in p.stdout:
                sys.stdout.write(line)
                lines.append(line)
            code, said = p.wait(), "".join(lines)
        if code != 0:
            if refused and refused in said:
                print(f"== {rel(d)}: refused as documented: {refused}", flush=True)
                return 0
            print(f"!! {rel(d)}: `{command}` failed", file=sys.stderr)
            return 1
    return 0


def cmd_dev_checks(args):
    d = (ROOT / args.dir).resolve()
    for check in load(d / "scenario.toml").get("dev-checks", []):
        print(check)


def cmd_lint(_args):
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    listed = set(re.findall(r"^\| `([0-9a-z][^`]*/[^`]*)/` \|", readme, re.M))
    found = {rel(d) for d, _ in manifests()}
    problems = []
    for d in sorted(found - listed):
        problems.append(f"{d}: has a scenario.toml but no row in README.md")
    for d in sorted(listed - found):
        problems.append(f"{d}: listed in README.md but has no scenario.toml")
    for project in sorted(ROOT.glob("*/*/jk.toml")) + sorted(ROOT.glob("05-recipes/*/*/jk.toml")):
        d = project.parent
        if not (d / "scenario.toml").exists() and rel(d).count("/") in (1, 2):
            problems.append(f"{rel(d)}: a project with no scenario.toml")
    for d, _ in manifests():
        if rel(d).startswith("bench/"):
            continue
        agents, claude = d / "AGENTS.md", d / "CLAUDE.md"
        if not agents.exists() or "<!-- BEGIN:jumpkick" not in agents.read_text(encoding="utf-8"):
            problems.append(f"{rel(d)}: no AGENTS.md with jk's section (run `jk agents {rel(d)}`)")
        elif not claude.exists() or "@AGENTS.md" not in claude.read_text(encoding="utf-8"):
            problems.append(f"{rel(d)}: no CLAUDE.md importing AGENTS.md (run `jk agents {rel(d)}`)")
    for d, _ in manifests():
        readme = d / "README.md"
        if not readme.exists():
            continue
        text = readme.read_text(encoding="utf-8")
        for v in sorted(pinned_versions(d)):
            if re.search(r"(?<![\w.])" + re.escape(v) + r"(?![\w]|\.\d)", text):
                problems.append(f"{rel(d)}/README.md: names {v}, a version jk.toml pins (name the dependency, not its number)")
    problems += stale_first_party_pins()
    for p in problems:
        print(p, file=sys.stderr)
    return 1 if problems else 0


FIRST_PARTY = re.compile(r"cc\.jumpkick(?:\.[\w-]+)*:[\w-]+:(\d[\w.+-]*)")


def version_key(v):
    return tuple(int(n) for n in re.findall(r"\d+", v))


def stale_first_party_pins():
    """JumpKick's own artifacts (a guard pack `extends`, jk-plugin-sdk, a plugin's `sdk`) pinned at
    another release than the newest jk that wrote a lock here: the locks moved to a release and
    these did not, and an older release's artifacts may be gone from jumpkick.build."""
    writers = set()
    for lock in ROOT.glob("**/jk-lock.toml"):
        if SKIP_DIRS & set(lock.relative_to(ROOT).parts):
            continue
        text = lock.read_text(encoding="utf-8")
        m = re.search(r'^generated-by = "jk ([^"]+)"', text, re.M)
        if m and "SNAPSHOT" not in m[1]:
            writers.add(m[1])
        # A lock whose graph did not move keeps its generated-by; its starter-pack rows still say
        # which jk wrote it, as a jk pins them at its own version only.
        for v in re.findall(r'^source = "pack:java"\nversion = "([^"]+)"', text, re.M):
            if "SNAPSHOT" not in v:
                writers.add(v)
    if not writers:
        return []
    want = max(writers, key=version_key)
    problems = []
    for pattern in ("**/jk.toml", "**/jk-guards.toml", "**/jk-plugin.toml"):
        for f in sorted(ROOT.glob(pattern)):
            parts = set(f.relative_to(ROOT).parts)
            if SKIP_DIRS & parts or "bench" in parts:
                continue
            for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
                found = FIRST_PARTY.findall(line)
                if f.name == "jk-plugin.toml":
                    found += re.findall(r'^sdk\s*=\s*"([^"]+)"', line)
                for v in found:
                    if v != want:
                        problems.append(f"{rel(f.parent)}/{f.name}:{n}: pins JumpKick's {v}; the locks are written by jk {want} (move it with them)")
    return problems


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("list")
    p.add_argument("--cadence", choices=CADENCES, default="manual")
    p.add_argument("--have", help="comma-separated needs this host meets")
    p.add_argument("--dev", action="store_true", help="only scenarios run under jk dev")
    p.set_defaults(func=cmd_list)
    p = sub.add_parser("check")
    p.add_argument("dir")
    p.set_defaults(func=cmd_check)
    p = sub.add_parser("dev-checks")
    p.add_argument("dir")
    p.set_defaults(func=cmd_dev_checks)
    p = sub.add_parser("lint")
    p.set_defaults(func=cmd_lint)
    args = parser.parse_args()
    sys.exit(args.func(args) or 0)


if __name__ == "__main__":
    main()
