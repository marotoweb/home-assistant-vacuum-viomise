"""Build the release body from CHANGELOG.md for the tag being released."""
from __future__ import annotations

import os
import re


def section(text: str, name: str) -> str:
    pattern = re.compile(
        r"^## \[" + re.escape(name) + r"\][^\n]*\n(.*?)(?=^## \[|\Z)",
        re.MULTILINE | re.DOTALL,
    )
    match = pattern.search(text)
    return match.group(1).strip() if match else ""


version = os.environ["VERSION"]
with open("CHANGELOG.md", encoding="utf-8") as changelog:
    text = changelog.read()

body = section(text, version) or section(text, "Unreleased")
if not body:
    body = f"Release {version}. See CHANGELOG.md for details."

with open("release_body.md", "w", encoding="utf-8") as output:
    output.write(f"## {version}\n\n{body}\n")
