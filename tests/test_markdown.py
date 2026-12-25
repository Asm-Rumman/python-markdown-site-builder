from mdsite.markdown import render, render_inline


def test_heading_levels():
    assert render("# One") == "<h1>One</h1>"
    assert render("### Three") == "<h3>Three</h3>"


def test_paragraph_joins_lines():
    assert render("line one\nline two") == "<p>line one line two</p>"


def test_inline_styles():
    assert render_inline("**b** and *i* and `c`") == "<strong>b</strong> and <em>i</em> and <code>c</code>"


def test_inline_code_is_not_formatted():
    assert render_inline("`*not italic*`") == "<code>*not italic*</code>"


def test_link_and_image():
    assert render_inline("[x](http://a.b)") == '<a href="http://a.b">x</a>'
    assert render_inline("![alt](pic.png)") == '<img src="pic.png" alt="alt">'


def test_html_is_escaped():
    assert render("<script>alert(1)</script>") == "<p>&lt;script&gt;alert(1)&lt;/script&gt;</p>"


def test_javascript_links_are_blocked():
    assert 'href="#"' in render_inline("[bad](javascript:alert(1))")


def test_lists():
    assert render("- a\n- b") == "<ul><li>a</li><li>b</li></ul>"
    assert render("1. a\n2. b") == "<ol><li>a</li><li>b</li></ol>"


def test_blockquote_and_rule():
    assert render("> quoted") == "<blockquote><p>quoted</p></blockquote>"
    assert render("---") == "<hr>"


def test_fenced_code_is_escaped_and_kept_verbatim():
    result = render("~~~python\nif a < b:\n    pass\n~~~")
    assert result == '<pre><code class="language-python">if a &lt; b:\n    pass</code></pre>'


def test_unclosed_fence_does_not_crash():
    assert "<pre><code>" in render("```\nno end")


def test_empty_input():
    assert render("") == ""
