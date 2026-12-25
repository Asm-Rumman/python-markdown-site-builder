"""Parse a simple front matter block at the top of a Markdown file.

Format (only "key: value" lines are supported):

    ---
    title: My page
    date: 2026-12-25
    ---
    Body text starts here.
"""

from typing import Dict, Tuple


def split_front_matter(text: str) -> Tuple[Dict[str, str], str]:
    """Return (metadata, body). If there is no front matter, metadata is empty."""
    lines = text.replace("\r\n", "\n").split("\n")
    if not lines or lines[0].strip() != "---":
        return {}, text
    meta: Dict[str, str] = {}
    for index in range(1, len(lines)):
        line = lines[index]
        if line.strip() == "---":
            body = "\n".join(lines[index + 1:]).lstrip("\n")
            return meta, body
        if not line.strip():
            continue
        if ":" not in line:
            raise ValueError("Invalid front matter line: %r" % line)
        key, value = line.split(":", 1)
        meta[key.strip().lower()] = value.strip()
    raise ValueError("Front matter block is not closed with '---'")
