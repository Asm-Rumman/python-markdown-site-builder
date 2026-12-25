from mdsite.cli import main


def test_build_command(tmp_path, capsys):
    content = tmp_path / "c"
    content.mkdir()
    (content / "index.md").write_text("# Hi", encoding="utf-8")
    code = main(["build", str(content), str(tmp_path / "out"), "--title", "T"])
    assert code == 0
    assert (tmp_path / "out" / "index.html").exists()
    assert "Done: 1 page(s)." in capsys.readouterr().out


def test_missing_content_returns_error(tmp_path, capsys):
    code = main(["build", str(tmp_path / "missing"), str(tmp_path / "out")])
    assert code == 1
    assert "Error:" in capsys.readouterr().err
