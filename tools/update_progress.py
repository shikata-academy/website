#!/usr/bin/env python3
"""Refresh data/progress.json from the private game repository's issues.

    python3 tools/update_progress.py            write data/progress.json
    python3 tools/update_progress.py --check    print what would be written, change nothing

What leaves the private repository, and nothing else:
  * per milestone F1..F8: how many issues exist and how many are closed (two numbers);
  * for closed issues that carry the label `public`: the sentence written by hand under the
    heading "## Public note" in the issue. Never the title, never the rest of the text.
    An issue with the label and no such section is skipped and reported.

Access: the environment variable ROADMAP_TOKEN (a read-only token for that one repository, used by
the scheduled job), or, on a laptop without it, the `gh` command already signed in.
"""
import json
import os
import re
import subprocess
import sys
import urllib.request
from datetime import date
from pathlib import Path

REPO = "shikata-academy/shikata-academy"
LABEL = "public"
OUT = Path(__file__).resolve().parent.parent / "data" / "progress.json"
MAX_NOTE = 220


def api(path: str) -> list:
    """GET every page of a list endpoint."""
    items, page = [], 1
    token = os.environ.get("ROADMAP_TOKEN")
    while True:
        sep = "&" if "?" in path else "?"
        url = f"repos/{REPO}/{path}{sep}per_page=100&page={page}"
        if token:
            req = urllib.request.Request("https://api.github.com/" + url, headers={
                "Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json",
                "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "shikata-roadmap"})
            with urllib.request.urlopen(req, timeout=30) as r:
                chunk = json.load(r)
        else:
            out = subprocess.run(["gh", "api", url], capture_output=True, text=True)
            if out.returncode != 0:
                raise SystemExit(f"gh api failed: {out.stderr.strip()}")
            chunk = json.loads(out.stdout)
        items += chunk
        if len(chunk) < 100:
            return items
        page += 1


def public_note(body: str) -> str | None:
    m = re.search(r"^##\s*Public note\s*\n(.*?)(?=^##\s|\Z)", body or "", re.S | re.M | re.I)
    if not m:
        return None
    text = re.sub(r"<!--.*?-->", "", m.group(1), flags=re.S)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)      # links → their text
    text = re.sub(r"[`*_>#]|^- \[.\]\s*", "", text, flags=re.M)  # markdown marks
    text = " ".join(text.split())
    if not text or re.search(r"#\d+|https?://|@\w", text):      # no issue numbers, links or handles
        return None
    return text[:MAX_NOTE].rstrip()


def main() -> int:
    phases = {}
    for m in api("milestones?state=all"):
        if re.fullmatch(r"F[1-8]", m["title"]):
            phases[m["title"]] = {"total": m["open_issues"] + m["closed_issues"], "closed": m["closed_issues"]}
    notes, skipped = [], 0
    for i in api(f"issues?state=closed&labels={LABEL}"):
        if "pull_request" in i:
            continue
        phase = (i.get("milestone") or {}).get("title", "")
        text = public_note(i.get("body", ""))
        if not text or phase not in phases:
            skipped += 1
            continue
        notes.append({"date": i["closed_at"][:10], "phase": phase, "text": text})
    notes.sort(key=lambda n: (n["date"], n["text"]), reverse=True)

    new = {"updated": date.today().isoformat(), "phases": dict(sorted(phases.items())), "notes": notes}
    old = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {}
    same = {k: v for k, v in old.items() if k != "updated"} == {k: v for k, v in new.items() if k != "updated"}
    done = sum(p["closed"] for p in phases.values())
    total = sum(p["total"] for p in phases.values())
    print(f"{done} of {total} steps done; {len(notes)} public notes; {skipped} labelled issues skipped (no usable note)")
    if "--check" in sys.argv:
        print(json.dumps(new, indent=2, ensure_ascii=False))
        return 0
    if same:
        print("no change")
        return 0
    OUT.write_text(json.dumps(new, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"written {OUT.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
