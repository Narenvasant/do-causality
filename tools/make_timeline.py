"""
Write docs/timeline.md from tools/pull_requests.json, with each pull request's merge
date and size read from GitHub through the gh command line tool.

    python tools/make_timeline.py
"""

from __future__ import annotations

import json
import subprocess
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPOSITORY = "cram2/cognitive_robot_abstract_machine"
CACHE = ROOT / "tools" / "pull_request_details.json"


def details(numbers: list[int]) -> dict[str, dict]:
    known = json.loads(CACHE.read_text()) if CACHE.exists() else {}
    for number in numbers:
        if str(number) in known and known[str(number)].get("mergedAt"):
            continue
        output = subprocess.run(
            ["gh", "pr", "view", str(number), "--repo", REPOSITORY, "--json", "title,mergedAt,additions,deletions,changedFiles,state"],
            check=True,
            capture_output=True,
            text=True,
        ).stdout
        known[str(number)] = json.loads(output)
    CACHE.write_text(json.dumps(known, indent=1, ensure_ascii=False))
    return known


def main() -> None:
    catalogue = json.loads((ROOT / "tools" / "pull_requests.json").read_text())
    entries = catalogue["pull_requests"] + catalogue["in_review"]
    known = details([entry["number"] for entry in entries])
    merged = [entry for entry in catalogue["pull_requests"]]
    added = sum(known[str(entry["number"])]["additions"] for entry in merged)
    lines = [
        "# Timeline",
        "",
        '<p class="lead">Every piece of this work went into '
        f'<a href="https://github.com/{REPOSITORY}">CRAM</a> as a reviewed pull request: '
        f"<strong>{len(merged)} merged</strong>, about <strong>{round(added, -3):,.0f} lines</strong> added. "
        "Each one is linked, so every claim on this site can be checked at its source.</p>",
        "",
    ]
    for phase in catalogue["phases"]:
        members = [entry for entry in entries if entry["phase"] == phase["key"]]
        members.sort(key=lambda entry: known[str(entry["number"])].get("mergedAt") or "9999")
        lines += [f"## {phase['title']}", "", f'<p class="lead">{phase["summary"]}</p>', "", '<div class="timeline">']
        for entry in members:
            info = known[str(entry["number"])]
            when = (
                date.fromisoformat(info["mergedAt"][:10]).strftime("%d %b %Y")
                if info.get("mergedAt")
                else "in review"
            )
            lines += [
                '<div class="event">',
                f'<div class="date">{when} · #{entry["number"]} · +{info["additions"]:,} lines</div>',
                f'<div class="title"><a href="https://github.com/{REPOSITORY}/pull/{entry["number"]}">{info["title"].strip()}</a></div>',
                f'<div>{entry["text"]}</div>',
                "</div>",
            ]
        lines += ["</div>", ""]
    (ROOT / "docs" / "timeline.md").write_text("\n".join(lines))
    print(f"{len(merged)} merged, {added:,} lines added")


if __name__ == "__main__":
    main()
