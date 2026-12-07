"""Build the release body and title from CHANGELOG.md for the tag being released."""
from __future__ import annotations

import os
import re


def section(text: str, name: str) -> tuple[str, str]:
    pattern = re.compile(
        r"^## \[" + re.escape(name) + r"\](?: - ([^\n]*))?\n(.*?)(?=^## \[|\Z)",
        re.MULTILINE | re.DOTALL,
    )
    match = pattern.search(text)
    if not match:
        return "", ""
    return (match.group(1) or "").strip(), match.group(2).strip()


version = os.environ["VERSION"]
with open("CHANGELOG.md", encoding="utf-8") as changelog:
    text = changelog.read()

title, body = section(text, version)
if not body:
    title, body = section(text, "Unreleased")
if not body:
    body = f"Release {version}. See CHANGELOG.md for details."

with open("release_body.md", "w", encoding="utf-8") as output:
    output.write(body + "\n")

title = title or "Release notes"
github_output = os.environ.get("GITHUB_OUTPUT")
if github_output:
    with open(github_output, "a", encoding="utf-8") as output:
        output.write(f"title={title}\n")
else:
    print(title)
