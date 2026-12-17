from common import front_matter as fm

TAGS = {"ai-agents", "rate-limiting"}


def doc(body: str) -> str:
    return f"---\n{body}\n---\ntext\n"


def test_clean_post_passes():
    assert fm.problems(doc("date: 2026-12-17 10:00:00 +0000\ntags:\n  - ai-agents"), TAGS) == []


def test_empty_date_is_reported():
    assert "empty `date:`" in fm.problems(doc("title: x\ndate:"), TAGS)[0]


def test_missing_date_is_fine_for_drafts():
    assert fm.problems(doc("title: x"), TAGS) == []


def test_unknown_tag_and_long_description():
    found = fm.problems(doc("description: " + "x" * 161 + "\ntags:\n  - nope"), TAGS)
    assert len(found) == 2


def test_legacy_post_only_checks_date():
    assert fm.problems(doc("description: " + "x" * 200 + "\ntags:\n  - nope"), TAGS, legacy=True) == []


def test_check_paths_marks_legacy_by_filename(tmp_path):
    (tmp_path / "2023-08-30-old.md").write_text(doc("description: " + "x" * 200), encoding="utf-8")
    (tmp_path / "2026-12-01-new.md").write_text(doc("description: " + "x" * 200), encoding="utf-8")
    (tmp_path / "template.md").write_text(doc("date:"), encoding="utf-8")
    report = fm.check_paths([tmp_path], TAGS)
    assert len(report) == 1 and "2026-12-01-new.md" in report[0]


def test_repo_tags_file_loads():
    assert "ai-agents" in fm.allowed_tags()
