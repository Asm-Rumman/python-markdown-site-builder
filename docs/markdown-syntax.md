# Supported Markdown syntax

| Feature | Example |
|---|---|
| Headings | `# Title` to `###### Small` |
| Bold / italic | `**bold**`, `*italic*` |
| Inline code | `` `code` `` |
| Links / images | `[text](url)`, `![alt](src)` |
| Lists | `- item`, `1. item` |
| Quote | `> quoted text` |
| Code block | three backticks or `~~~` fences |
| Rule | `---` |

Not supported: tables, nested lists, reference links, raw HTML (raw HTML is escaped on purpose).

Front matter at the top of a file sets `title` and `date`:

    ---
    title: My page
    date: 2026-12-25
    ---
