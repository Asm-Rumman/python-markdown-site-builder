import pytest

from mdsite.builder import build_site, collect_pages


@pytest.fixture
def content(tmp_path):
    root = tmp_path / "content"
    (root / "posts").mkdir(parents=True)
    (root / "index.md").write_text("---\ntitle: Home\n---\n# Hi", encoding="utf-8")
    (root / "about.md").write_text("About text", encoding="utf-8")
    (root / "posts" / "old.md").write_text("---\ntitle: Old\ndate: 2026-01-01\n---\nx", encoding="utf-8")
    (root / "posts" / "new.md").write_text("---\ntitle: New\ndate: 2026-06-01\n---\ny", encoding="utf-8")
    return root


def test_collect_pages_uses_title_fallback(content):
    titles = {p.url: p.title for p in collect_pages(content)}
    assert titles["about.html"] == "About"
    assert titles["posts/new.html"] == "New"


def test_build_writes_all_pages(content, tmp_path):
    out = tmp_path / "public"
    written = build_site(content, out, "Demo")
    assert len(written) == 4
    assert (out / "posts" / "new.html").exists()


def test_index_lists_posts_newest_first(content, tmp_path):
    out = tmp_path / "public"
    build_site(content, out, "Demo")
    index = (out / "index.html").read_text(encoding="utf-8")
    assert index.index("New") < index.index("Old")


def test_nested_pages_link_back_with_relative_paths(content, tmp_path):
    out = tmp_path / "public"
    build_site(content, out, "Demo")
    page = (out / "posts" / "new.html").read_text(encoding="utf-8")
    assert 'href="../about.html"' in page


def test_site_title_is_escaped(content, tmp_path):
    build_site(content, tmp_path / "public", "<b>Hack</b>")
    index = (tmp_path / "public" / "index.html").read_text(encoding="utf-8")
    assert "&lt;b&gt;Hack&lt;/b&gt;" in index


def test_missing_folder_raises(tmp_path):
    with pytest.raises(FileNotFoundError):
        build_site(tmp_path / "nope", tmp_path / "out")


def test_empty_folder_raises(tmp_path):
    (tmp_path / "empty").mkdir()
    with pytest.raises(ValueError):
        build_site(tmp_path / "empty", tmp_path / "out")
