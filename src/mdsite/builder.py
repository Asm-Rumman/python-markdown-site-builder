"""Walk a content folder, render every .md file and write HTML into an output folder."""

from dataclasses import dataclass
from pathlib import Path
from typing import List

from .frontmatter import split_front_matter
from .markdown import render
from .templates import PAGE_TEMPLATE, escape, fill


@dataclass
class Page:
    source: Path
    url: str          # path of the output file relative to the output folder
    title: str
    date: str
    html: str


def _title_for(meta: dict, path: Path) -> str:
    return meta.get("title") or path.stem.replace("-", " ").replace("_", " ").title()


def collect_pages(content_dir: Path) -> List[Page]:
    """Read all Markdown files below content_dir and render them."""
    if not content_dir.is_dir():
        raise FileNotFoundError("Content folder not found: %s" % content_dir)
    pages: List[Page] = []
    for path in sorted(content_dir.rglob("*.md")):
        meta, body = split_front_matter(path.read_text(encoding="utf-8"))
        relative = path.relative_to(content_dir).with_suffix(".html")
        pages.append(
            Page(
                source=path,
                url=relative.as_posix(),
                title=_title_for(meta, path),
                date=meta.get("date", ""),
                html=render(body),
            )
        )
    return pages


def _nav(pages: List[Page], current: Page) -> str:
    depth = current.url.count("/")
    prefix = "../" * depth
    links = []
    for page in pages:
        if page.url.count("/") == 0:  # only top level pages appear in the menu
            links.append('<a href="%s%s">%s</a>' % (prefix, page.url, escape(page.title)))
    return " ".join(links)


def _post_index(pages: List[Page], prefix: str) -> str:
    posts = [p for p in pages if p.url.startswith("posts/")]
    posts.sort(key=lambda p: (p.date, p.title), reverse=True)
    if not posts:
        return ""
    items = "".join(
        '<li><a href="%s%s">%s</a> <small>%s</small></li>' % (prefix, p.url, escape(p.title), escape(p.date))
        for p in posts
    )
    return "<h2>Posts</h2><ul>%s</ul>" % items


def build_site(content_dir: Path, output_dir: Path, site_title: str = "My Site") -> List[Path]:
    """Build the whole site and return the list of files written."""
    pages = collect_pages(Path(content_dir))
    if not pages:
        raise ValueError("No .md files found in %s" % content_dir)
    output_dir = Path(output_dir)
    written: List[Path] = []
    for page in pages:
        content = page.html
        if page.url == "index.html":
            content += _post_index(pages, "")
        target = output_dir / page.url
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(
            fill(
                PAGE_TEMPLATE,
                {
                    "title": escape(page.title),
                    "site_title": escape(site_title),
                    "nav": _nav(pages, page),
                    "content": content,
                },
            ),
            encoding="utf-8",
        )
        written.append(target)
    return written
