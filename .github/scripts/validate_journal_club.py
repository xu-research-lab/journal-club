#!/usr/bin/env python3
"""Validate journal-club report Markdown files in PRs."""
import os
import re
import sys

REQUIRED_FIELDS = ("title", "date", "presenter", "paper_title")
BAD_IMG_PREFIXES = ("/Users/", "/home/", "C:\\", "D:\\", "file://")


def parse_frontmatter(text):
    m = re.match(r"^---\s*\n(.*?)\n---", text, re.DOTALL)
    if not m:
        return None, "Missing YAML frontmatter (--- ... ---)"
    fm = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.lstrip().startswith("#") and not line.startswith(" "):
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip().strip("'\"")
    return fm, None


def validate_file(path):
    errors = []
    if os.path.basename(path) == "_template.md":
        return errors

    with open(path, encoding="utf-8") as f:
        text = f.read()

    fm, err = parse_frontmatter(text)
    if err:
        return [f"{path}: {err}"]

    for field in REQUIRED_FIELDS:
        if not fm.get(field):
            errors.append(f"{path}: missing required frontmatter field `{field}`")

    if not fm.get("paper_doi") and not fm.get("citation_key"):
        errors.append(f"{path}: provide at least one of `paper_doi` or `citation_key`")

    report_dir = os.path.dirname(path)
    for m in re.finditer(r"!\[[^\]]*\]\(([^)\s]+)", text):
        img = m.group(1)
        if img.startswith(("http://", "https://")):
            continue
        if img.startswith(BAD_IMG_PREFIXES) or re.match(r"^[A-Za-z]:[\\/]", img):
            errors.append(f"{path}: local absolute image path `{img}` is not portable; upload to repo or drag into GitHub editor")
            continue
        img_path = os.path.normpath(os.path.join(report_dir, img))
        if not os.path.exists(img_path):
            errors.append(f"{path}: referenced image `{img}` not found at `{img_path}`")

    return errors


def main():
    files = sys.argv[1:]
    if not files:
        print("No journal-club files to validate.")
        return
    all_errors = []
    for path in files:
        if os.path.isfile(path) and path.endswith(".md"):
            all_errors.extend(validate_file(path))
    if all_errors:
        print("\n".join(all_errors), file=sys.stderr)
        sys.exit(1)
    print(f"Validated {len(files)} journal-club file(s) successfully.")


if __name__ == "__main__":
    main()
