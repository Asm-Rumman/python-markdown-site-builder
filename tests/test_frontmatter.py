import pytest

from mdsite.frontmatter import split_front_matter


def test_parses_keys_and_body():
    meta, body = split_front_matter("---\nTitle: Hi\ndate: 2026-01-01\n---\nText")
    assert meta == {"title": "Hi", "date": "2026-01-01"}
    assert body == "Text"


def test_no_front_matter():
    meta, body = split_front_matter("Just text")
    assert meta == {} and body == "Just text"


def test_unclosed_block_raises():
    with pytest.raises(ValueError):
        split_front_matter("---\ntitle: x\nbody")


def test_bad_line_raises():
    with pytest.raises(ValueError):
        split_front_matter("---\nnot a pair\n---\n")
