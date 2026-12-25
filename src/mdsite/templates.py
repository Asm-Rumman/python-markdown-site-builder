"""HTML page template and a tiny {{placeholder}} substitution helper."""

import html
import re
from typing import Dict

PAGE_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{title}} | {{site_title}}</title>
<style>
body{font-family:system-ui,sans-serif;max-width:46rem;margin:0 auto;padding:1rem;line-height:1.6;color:#1f2933}
nav a{margin-right:1rem}
pre{background:#f1f3f5;padding:.8rem;overflow:auto}
code{background:#f1f3f5;padding:0 .2rem}
blockquote{border-left:4px solid #ced4da;margin-left:0;padding-left:1rem;color:#495057}
footer{margin-top:2rem;color:#868e96;font-size:.85rem}
</style>
</head>
<body>
<header><h1>{{site_title}}</h1><nav>{{nav}}</nav></header>
<main>
{{content}}
</main>
<footer>Built with mdsite</footer>
</body>
</html>
"""

_PLACEHOLDER = re.compile(r"\{\{(\w+)\}\}")


def fill(template: str, values: Dict[str, str]) -> str:
    """Replace each {{name}} with values[name]; unknown names raise KeyError.

    Values are inserted as-is, so escape text values before passing them in.
    """
    return _PLACEHOLDER.sub(lambda match: values[match.group(1)], template)


def escape(text: str) -> str:
    return html.escape(text, quote=True)
