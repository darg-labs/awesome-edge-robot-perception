#!/usr/bin/env python3
"""Build data/corpus.csv from the entries in README.md.

Uses only the Python standard library and the GitHub CLI (`gh`), which must be
installed and authenticated. For every entry that links to a GitHub repository,
the script queries `gh api repos/OWNER/NAME` and records the canonical
owner/name (after any rename), stars, licence, last push time, archived flag and
the repository description. Entries that link elsewhere (datasets, papers,
GitLab projects) are written with the GitHub columns left empty.

Usage:
    python3 scripts/build_corpus.py [--readme README.md] [--out data/corpus.csv]
"""

import argparse
import csv
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

COLUMNS = [
    "section",
    "name",
    "url",
    "owner_repo",
    "stars",
    "license_spdx",
    "pushed_at",
    "archived",
    "description_from_github",
]

# Headings that hold navigation or boilerplate rather than list entries.
SKIP_SECTIONS = {"Contents", "Disclosure", "Contributing", "License"}

ENTRY_RE = re.compile(r"^- \[(?P<name>[^\]]+)\]\((?P<url>[^)\s]+)\) - (?P<desc>.+)$")
GITHUB_RE = re.compile(r"^https://github\.com/(?P<owner>[^/\s]+)/(?P<repo>[^/\s#?]+)/?$")


def parse_readme(path):
    """Yield (section, name, url) for every list entry in the README."""
    section = None
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            section = line[3:].strip()
            continue
        if section is None or section in SKIP_SECTIONS:
            continue
        match = ENTRY_RE.match(line.strip())
        if match:
            yield section, match.group("name"), match.group("url")


def github_metadata(owner, repo):
    """Return repository metadata from the GitHub API via gh, or None on failure."""
    result = subprocess.run(
        ["gh", "api", f"repos/{owner}/{repo}"],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        print(f"warning: gh api repos/{owner}/{repo} failed: {result.stderr.strip()}", file=sys.stderr)
        return None
    return json.loads(result.stdout)


def build_rows(readme):
    rows = []
    for section, name, url in parse_readme(readme):
        row = dict.fromkeys(COLUMNS, "")
        row.update(section=section, name=name, url=url)
        match = GITHUB_RE.match(url)
        if match:
            meta = github_metadata(match.group("owner"), match.group("repo"))
            if meta is not None:
                canonical = meta.get("full_name", "")
                linked = f"{match.group('owner')}/{match.group('repo')}"
                if canonical.lower() != linked.lower():
                    print(f"warning: {linked} redirects to {canonical}; update the README link", file=sys.stderr)
                licence = meta.get("license") or {}
                row.update(
                    owner_repo=canonical,
                    stars=str(meta.get("stargazers_count", "")),
                    license_spdx=licence.get("spdx_id") or "",
                    pushed_at=meta.get("pushed_at") or "",
                    archived="true" if meta.get("archived") else "false",
                    description_from_github=(meta.get("description") or "").strip(),
                )
        rows.append(row)
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--readme", type=Path, default=ROOT / "README.md")
    parser.add_argument("--out", type=Path, default=ROOT / "data" / "corpus.csv")
    args = parser.parse_args()

    rows = build_rows(args.readme)
    if not rows:
        sys.exit("error: no entries found in README")

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=COLUMNS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    on_github = sum(1 for row in rows if row["owner_repo"])
    print(f"wrote {len(rows)} entries ({on_github} on GitHub) to {args.out.relative_to(ROOT) if args.out.is_relative_to(ROOT) else args.out}")


if __name__ == "__main__":
    main()
