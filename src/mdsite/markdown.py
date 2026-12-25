"""A small Markdown to HTML converter (no dependencies).

Supported: headings (#..######), paragraphs, **bold**, *italic*, `code`,
[links](url), ![images](src), bullet and numbered lists, > quotes,
fenced code blocks (``` or ~~~), and horizontal rules (---).
All raw HTML in the source is escaped.
"""

import html
import re
from typing import List

_CODE_SPAN = re.compile(r"`([^`]+)`")
_IMAGE = re.compile(r"!\[([^\]]*)\]\(([^)\s]+)\)")
_LINK = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
_BOLD = re.compile(r"\*\*(.+?)\*\*")
_ITALIC = re.compile(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)")
_HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
_BULLET = re.compile(r"^\s*[-*+]\s+(.*)$")
_NUMBERED = re.compile(r"^\s*\d+[.)]\s+(.*)$")
_RULE = re.compile(r"^\s*(-{3,}|\*{3,}|_{3,})\s*$")
_FENCE = re.compile(r"^\s*(```|~~~)\s*([\w+-]*)\s*$")


def _safe_url(url: str) -> str:
    """Block javascript: style URLs."""
    cleaned = url.strip()
    if re.match(r"^\s*(javascript|data|vbscript):", cleaned, re.IGNORECASE):
        return "#"
    return cleaned


def render_inline(text: str) -> str:
    """Convert inline Markdown in one line of text to HTML."""
    escaped = html.escape(text, quote=False)
    placeholders: List[str] = []

    def stash(match: "re.Match[str]") -> str:
        placeholders.append("<code>%s</code>" % match.group(1))
        return "\x00%d\x00" % (len(placeholders) - 1)

    escaped = _CODE_SPAN.sub(stash, escaped)
    escaped = _IMAGE.sub(
        lambda m: '<img src="%s" alt="%s">' % (html.escape(_safe_url(m.group(2)), quote=True), m.group(1)),
        escaped,
    )
    escaped = _LINK.sub(
        lambda m: '<a href="%s">%s</a>' % (html.escape(_safe_url(m.group(2)), quote=True), m.group(1)),
        escaped,
    )
    escaped = _BOLD.sub(r"<strong>\1</strong>", escaped)
    escaped = _ITALIC.sub(r"<em>\1</em>", escaped)
    for number, value in enumerate(placeholders):
        escaped = escaped.replace("\x00%d\x00" % number, value)
    return escaped


def render(markdown_text: str) -> str:
    """Convert a Markdown document to an HTML fragment."""
    lines = markdown_text.replace("\r\n", "\n").split("\n")
    out: List[str] = []
    paragraph: List[str] = []
    index = 0

    def flush_paragraph() -> None:
        if paragraph:
            out.append("<p>%s</p>" % render_inline(" ".join(p.strip() for p in paragraph)))
            paragraph.clear()

    while index < len(lines):
        line = lines[index]

        fence = _FENCE.match(line)
        if fence:
            flush_paragraph()
            marker, language = fence.group(1), fence.group(2)
            code_lines: List[str] = []
            index += 1
            while index < len(lines) and not lines[index].strip().startswith(marker):
                code_lines.append(lines[index])
                index += 1
            index += 1  # skip closing fence (or end of file)
            css = ' class="language-%s"' % html.escape(language) if language else ""
            out.append("<pre><code%s>%s</code></pre>" % (css, html.escape("\n".join(code_lines))))
            continue

        if not line.strip():
            flush_paragraph()
            index += 1
            continue

        heading = _HEADING.match(line)
        if heading:
            flush_paragraph()
            level = len(heading.group(1))
            out.append("<h%d>%s</h%d>" % (level, render_inline(heading.group(2)), level))
            index += 1
            continue

        if _RULE.match(line):
            flush_paragraph()
            out.append("<hr>")
            index += 1
            continue

        if line.lstrip().startswith(">"):
            flush_paragraph()
            quote: List[str] = []
            while index < len(lines) and lines[index].lstrip().startswith(">"):
                quote.append(lines[index].lstrip()[1:].strip())
                index += 1
            out.append("<blockquote>%s</blockquote>" % render("\n".join(quote)))
            continue

        for pattern, tag in ((_BULLET, "ul"), (_NUMBERED, "ol")):
            if pattern.match(line):
                flush_paragraph()
                items: List[str] = []
                while index < len(lines) and pattern.match(lines[index]):
                    items.append("<li>%s</li>" % render_inline(pattern.match(lines[index]).group(1)))
                    index += 1
                out.append("<%s>%s</%s>" % (tag, "".join(items), tag))
                break
        else:
            paragraph.append(line)
            index += 1
            continue
        continue

    flush_paragraph()
    return "\n".join(out)
