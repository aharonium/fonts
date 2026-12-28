#!/usr/bin/env python3
"""Compare the font pack with the projects its fonts come from.

Reads upstreams.json. For every source with a "repo":

  policy "sync"    font files listed under "files" are copied here when they
                   change upstream. A file that was edited here is never
                   overwritten; it is reported instead.
  policy "watch"   nothing is copied. Changes upstream are only reported,
                   because the files need a human (renamed, sources only,
                   a different design, and so on).
  policy "pending" listed, but not checked. Change it to "sync" to add the
                   fonts to the pack.

"reviewed" is the upstream commit this pack was last compared with. The script
moves it forward, so each change is reported once.

Usage:
  python3 scripts/sync_upstreams.py                   check, copy, write report.md
  python3 scripts/sync_upstreams.py --dry-run         check only, change nothing
  python3 scripts/sync_upstreams.py --only sofer      one source
  python3 scripts/sync_upstreams.py --accept-upstream also replace files edited here
  python3 scripts/sync_upstreams.py --table           only rewrite UPSTREAMS.md

Needs git and fonttools. Works with any public git host.
"""
import argparse
import io
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "upstreams.json"
TABLE = ROOT / "UPSTREAMS.md"
FONT = re.compile(r"\.(ttf|otf)$", re.I)
LICENCE = re.compile(r"(licen[cs]e|ofl|copying|gnu-gpl)", re.I)
MAGIC = (b"\x00\x01\x00\x00", b"OTTO", b"true")


def git(repo, *args, text=True):
    done = subprocess.run(["git", "-C", str(repo), "-c", "core.quotepath=off", *args],
                          capture_output=True, check=True)
    return done.stdout.decode("utf-8", "replace") if text else done.stdout


def tree(repo, commit):
    """{path: blob hash} for one commit."""
    out = {}
    for line in git(repo, "ls-tree", "-r", "-z", commit).split("\0"):
        if line:
            meta, path = line.split("\t", 1)
            out[path] = meta.split()[2]
    return out


def local_hash(path):
    return git(ROOT, "hash-object", "--no-filters", str(path)).strip()


def plain(text):
    """Upstream commit messages are other people's text: no @mentions, links or markup."""
    return re.sub(r"[`<>\[\]|]", " ", text).replace("@", "(at)").replace("#", "no. ")[:160]


def describe(data):
    from fontTools.ttLib import TTFont
    font = TTFont(io.BytesIO(data), lazy=True)
    version = (font["name"].getDebugName(5) or "no version").split(";")[0].strip()
    return version, set(font.getBestCmap() or {})


def compare(old, new):
    try:
        new_version, new_chars = describe(new)
        if old is None:
            return new_version
        old_version, old_chars = describe(old)
    except Exception as error:  # a damaged font must not stop the other checks
        return f"could not be read: {plain(str(error))}"
    note = new_version if old_version == new_version else f"{old_version} → {new_version}"
    lost, gained = sorted(old_chars - new_chars), sorted(new_chars - old_chars)
    for label, chars in (("**no longer has**", lost), ("adds", gained)):
        if chars:
            shown = " ".join(f"U+{c:04X}" for c in chars[:12])
            note += f"; {label} {len(chars)} character(s): {shown}" + (" …" if len(chars) > 12 else "")
    return note


def check(source, workdir, args):
    """Returns the report lines for one source."""
    repo = Path(workdir) / source["id"]
    subprocess.run(["git", "clone", "-q", "--bare", "--filter=blob:none", "--", source["repo"], str(repo)],
                   check=True, capture_output=True, timeout=600)
    head = git(repo, "rev-parse", "HEAD").strip()
    reviewed = source.get("reviewed")
    now = tree(repo, head)
    before = {}
    if reviewed:
        try:
            before = tree(repo, reviewed)
        except subprocess.CalledProcessError:
            reviewed = None
    lines, documents, blocked = [], set(), False
    if source.get("reviewed") and not reviewed:
        lines.append("- ⚠ upstream rewrote its history, so what changed cannot be listed. Please compare by hand.")

    if source["policy"] == "sync":
        for local, upstream in source["files"].items():
            target = ROOT / local
            if upstream not in now:
                lines.append(f"- ⚠ `{upstream}` was renamed or removed upstream. Our copy is unchanged.")
                continue
            mine = local_hash(target) if target.exists() else None
            if mine == now[upstream]:
                continue
            if mine and mine != before.get(upstream) and not args.accept_upstream:
                lines.append(f"- ⚠ `{local}` was changed here, so it was **not** replaced.")
                blocked = True
                continue
            data = git(repo, "cat-file", "blob", now[upstream], text=False)
            if FONT.search(upstream) and data[:4] not in MAGIC:
                lines.append(f"- ⚠ `{upstream}` is not a font file any more. Our copy is unchanged.")
                blocked = True
                continue
            old = target.read_bytes() if target.exists() else None
            if FONT.search(upstream):
                lines.append(f"- {'updated' if mine else '**new**'} `{target.name}`: {compare(old, data)}")
            else:
                documents.add(target.name)
            if not args.dry_run:
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(data)
        if documents:
            lines.append("- documents updated: " + ", ".join(f"`{name}`" for name in sorted(documents)))
        lines = list(dict.fromkeys(lines))  # some fonts are kept in two folders
        known = set(source["files"].values()) | set(source.get("skip", []))
        for path in sorted(p for p in now if FONT.search(p) and p not in known and p not in before):
            lines.append(f"- upstream has a new font this pack does not list: `{plain(path)}`")

    if reviewed != head:
        watched = tuple(source.get("watch", [""]))
        changed = sorted(p for p in set(now) | set(before)
                         if now.get(p) != before.get(p) and p.startswith(watched)) if reviewed else []
        if source["policy"] == "watch" and changed:
            shown = ", ".join(f"`{plain(p)}`" for p in changed[:8])
            lines.append(f"- {len(changed)} file(s) changed: {shown}" + (" …" if len(changed) > 8 else ""))
        licences = [p for p in set(now) | set(before) if reviewed and now.get(p) != before.get(p)
                    and LICENCE.search(p.rsplit("/", 1)[-1]) and not FONT.search(p)]
        if licences and lines:
            lines.append("- ⚠ licence files changed, please read: " + ", ".join(f"`{plain(p)}`" for p in sorted(licences)))
        if lines and reviewed:
            subjects = git(repo, "log", "--format=%ad %s", "--date=short", f"{reviewed}..{head}").splitlines()
            lines += ["", "  Upstream's own notes:"] + [f"  - {plain(s)}" for s in subjects[:10]]
            if source["repo"].startswith("https://github.com/"):
                lines += ["", f"  [Compare upstream]({source['repo']}/compare/{reviewed[:12]}...{head[:12]})"]
        # If something was held back, keep comparing against the old commit next time.
        # A watched repo that changed only elsewhere is not news, so its pin stays put too.
        if not blocked and lines and not args.dry_run:
            source["reviewed"] = head
    return lines


def write_table(manifest):
    label = {"sync": "Updates proposed automatically", "watch": "Watched, updated by hand",
             "pending": "Ready to add"}
    out = ["# Where the fonts come from", "",
           "Made from `upstreams.json` by `scripts/sync_upstreams.py --table`. Edit that file, not this one.", "",
           "Every week a GitHub job compares this pack with the projects below and, if something changed, "
           "opens a pull request. Nothing changes in the pack until the pull request is merged.", ""]
    for policy in ("sync", "pending", "watch"):
        out += [f"## {label[policy]}", "", "| Fonts | Upstream | Upstream activity | Pack / upstream version | Notes |",
                "|---|---|---|---|---|"]
        for s in manifest["sources"]:
            if s["policy"] == policy:
                name = re.sub(r"^https://(github\.com/)?", "", s["repo"])
                out.append(f"| {s['fonts']} | [{name}]({s['repo']}) | {s['activity']} | {s.get('versions', '')} | {s.get('notes', '')} |")
        out.append("")
    out += ["## No upstream repository found", "", manifest["unconnected_note"], "", "| Fonts | Known source |", "|---|---|"]
    out += [f"| {u['fonts']} | {u['source']} |" for u in manifest["unconnected"]]
    TABLE.write_text("\n".join(out) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description="Compare the font pack with its upstream projects.")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--only", metavar="ID")
    parser.add_argument("--accept-upstream", action="store_true")
    parser.add_argument("--table", action="store_true")
    parser.add_argument("--report", default="report.md")
    args = parser.parse_args()
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if args.table:
        write_table(manifest)
        return 0
    if args.only and args.only not in {s["id"] for s in manifest["sources"]}:
        parser.error(f"no source called {args.only!r} in upstreams.json")

    report, failed = [], []
    with tempfile.TemporaryDirectory() as workdir:
        for source in manifest["sources"]:
            if source["policy"] == "pending" or (args.only and source["id"] != args.only):
                continue
            try:
                lines = check(source, workdir, args)
            except (subprocess.CalledProcessError, subprocess.TimeoutExpired) as error:
                print(f"could not check {source['id']}: {error}", file=sys.stderr)
                failed.append(source["id"])
                continue
            print(f"{source['id']}: {'changes' if lines else 'nothing new'}")
            if lines:
                report += [f"### {source['fonts']}", "", *lines, ""]
    if failed:
        report += ["### Could not be reached", "", *[f"- {name}" for name in failed], ""]
    if not args.dry_run:
        MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        write_table(manifest)
    Path(args.report).write_text("\n".join(report) or "Nothing new upstream.\n", encoding="utf-8")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
