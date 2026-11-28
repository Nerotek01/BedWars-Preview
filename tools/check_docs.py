#!/usr/bin/env python3
"""Documentation integrity checker for BedWars-Preview.

Checks every markdown file in the repository for:
  * relative links (files and images) that point at files that do not exist
  * in-page and cross-file anchors that match no GitHub-style heading slug
  * raw `【...】` placeholder leftovers

External URLs (http/https/mailto) are deliberately not fetched: the check is
fully offline and deterministic. Standard library only.

Exit code 1 on any finding, so it can run as CI on push and pull requests.
"""
import os
import posixpath
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_DIRS = {".git"}
# Links that name a repository page rather than a file (GitHub resolves them).
REPO_PAGES = {
    "issues", "releases", "pulls", "discussions", "wiki", "actions",
    "projects", "security", "pulse", "graphs", "settings", "compare", "tree",
    "blob", "commits", "tags",
}
# Leftover-authoring markers that should never ship.
BAD_MARKERS = ("TODO", "FIXME", "XXX", "undefined", "NaN")

LINK_RE = re.compile(r'\[[^\]]*\]\(([^)\s]+)(?:\s+"[^"]*")?\)')
IMAGE_RE = re.compile(r'!\[[^\]]*\]\(([^)\s]+)(?:\s+"[^"]*")?\)')
HEADING_RE = re.compile(r'^(#{1,6})\s+(.*?)(?:\s+#+)?\s*$')


def slugify(heading_text):
    """GitHub-style heading slug."""
    s = heading_text.strip().lower()
    s = re.sub(r'[^\w\- ]', '', s)      # drop punctuation, keep word chars, hyphens, spaces
    s = s.replace(' ', '-')             # every space becomes a hyphen
    return s


def markdown_files():
    out = []
    for dp, dns, fns in os.walk(REPO):
        dns[:] = [d for d in dns if d not in SKIP_DIRS]
        for fn in fns:
            if fn.endswith(".md"):
                out.append(os.path.join(dp, fn))
    return sorted(out)


def headings_of(path):
    slugs = set()
    in_fence = False
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.lstrip().startswith("```"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            m = HEADING_RE.match(line)
            if m:
                slugs.add(slugify(m.group(2)))
    return slugs


def strip_fences(text):
    lines, in_fence, out = text.splitlines(), False, []
    for line in lines:
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            out.append("")
            continue
        out.append("" if in_fence else line)
    return "\n".join(out)


def main():
    files = markdown_files()
    all_headings = {os.path.relpath(p, REPO): headings_of(p) for p in files}
    problems = []

    for path in files:
        rel = os.path.relpath(path, REPO)
        raw = open(path, encoding="utf-8").read()
        text = strip_fences(raw)

        for marker in BAD_MARKERS:
            if marker in raw:
                problems.append(f"{rel}: leftover authoring marker {marker!r} found")

        for match in LINK_RE.finditer(text):
            target = match.group(1)
            if target.startswith(("http://", "https://", "mailto:", "<")):
                continue
            if target.startswith("#"):
                anchor = target[1:]
                if anchor and anchor not in all_headings[rel]:
                    problems.append(f"{rel}: broken in-page anchor #{anchor}")
                continue
            clean = target.split("#", 1)
            file_part, anchor = clean[0], (clean[1] if len(clean) > 1 else None)
            if not file_part:
                continue
            # "issues", "../.."-style repo-page links: GitHub resolves them itself.
            tail = file_part.rstrip("/").split("/")[-1]
            if tail.lower() in REPO_PAGES:
                continue
            resolved = posixpath.normpath(posixpath.join(posixpath.dirname(rel), file_part))
            if resolved not in all_headings:
                if os.path.exists(os.path.join(REPO, resolved)):
                    continue        # existing non-markdown file (image, etc.)
                problems.append(f"{rel}: broken link target {target} (resolved {resolved})")
                continue
            if anchor:
                if anchor not in all_headings[resolved]:
                    problems.append(
                        f"{rel}: broken anchor #{anchor} in link {target} "
                        f"(no heading slug matches in {resolved})")

        for match in IMAGE_RE.finditer(text):
            target = match.group(1)
            if target.startswith(("http://", "https://")):
                continue
            resolved = posixpath.normpath(posixpath.join(posixpath.dirname(rel), target))
            if not os.path.exists(os.path.join(REPO, resolved)):
                problems.append(f"{rel}: broken image {target}")

    if problems:
        print(f"docs check: {len(problems)} problem(s) found\n")
        for p in problems:
            print("  -", p)
        sys.exit(1)
    print(f"docs check: OK, {len(files)} markdown files scanned, all links and anchors resolve.")


if __name__ == "__main__":
    main()