# python-markdown-site-builder

A small static site builder written in plain Python. It reads Markdown files from a folder and writes a ready-to-host HTML site, with a menu, a post list and no third-party packages. It is a learning project for my portfolio, written to practise parsing, file handling, packaging and testing.

## Problem it solves

Writing simple web pages is easier in Markdown than in raw HTML. Big site generators are powerful but hide how things work. This project does the whole job in about 250 lines so the steps are easy to read: front matter, Markdown to HTML, templating and file output.

## Features

- Converts headings, paragraphs, bold, italic, inline code, links, images, bullet and numbered lists, quotes, fenced code blocks and horizontal rules
- Escapes raw HTML and blocks `javascript:` links, so page text cannot inject scripts
- Front matter (`title`, `date`) at the top of each file
- Builds a top-level menu with correct relative links for pages in sub folders
- Lists posts from `content/posts/` on the home page, newest first
- Clear error messages and exit code 1 when the content folder is missing or empty

## Tech stack

- Python 3.8 or newer (standard library only)
- pytest for the tests

## Project structure

~~~text
python-markdown-site-builder/
  src/mdsite/
    __init__.py       version
    __main__.py       lets you run python -m mdsite
    cli.py            command line interface
    builder.py        finds pages, builds menu and post list, writes files
    markdown.py       Markdown to HTML converter
    frontmatter.py    reads the --- block at the top of a file
    templates.py      page template and {{placeholder}} filling
  content/            sample site (index, about, one post)
  docs/markdown-syntax.md
  tests/              25 pytest tests
  pyproject.toml
  requirements-dev.txt
~~~

## Setup

~~~bash
git clone https://github.com/Asm-Rumman/python-markdown-site-builder.git
cd python-markdown-site-builder
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
~~~

## Usage

Run from the project folder (the sources live in `src/`):

~~~bash
PYTHONPATH=src python3 -m mdsite build content public --title "My Site"
~~~

On Windows PowerShell use `$env:PYTHONPATH="src"` first. Example output:

~~~text
wrote public/about.html
wrote public/index.html
wrote public/posts/first-post.html
Done: 3 page(s).
~~~

Open `public/index.html` in a browser. It shows the welcome text, a menu with Home and About, and a "Posts" list with the first post and its date. Pages inside `posts/` link back to the top-level pages with `../`.

If the content folder does not exist, the program prints `Error: Content folder not found: <path>` and exits with code 1.

## Running the tests

~~~bash
python3 -m pytest -q
~~~

Expected result: `25 passed`. The tests cover the Markdown converter (including HTML escaping and unclosed code fences), front matter errors, page building, relative links, post ordering and the command line.

## Limitations and next steps

- Not full CommonMark: no tables, nested lists, reference links or raw HTML (see `docs/markdown-syntax.md`)
- Front matter supports only simple `key: value` lines
- No live preview server, tags or RSS feed yet
- Ideas: copy a static assets folder, add an RSS file, support nested lists, add a `serve` command
