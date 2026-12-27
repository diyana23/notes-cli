"""тесты класса NoteBook"""

import pytest

from notescli.analyzers import NoteBook


def test_from_notes_list(sample_notes):
    book = NoteBook.from_notes_list(sample_notes)
    assert len(book) == 4


def test_from_json(notes_file):
    book = NoteBook.from_json(notes_file)
    assert len(book) == 4


def test_from_json_invalid(tmp_path):
    p = tmp_path / "bad.json"
    p.write_text('{"not": "list"}', encoding="utf-8")
    with pytest.raises(ValueError):
        NoteBook.from_json(p)


def test_from_json_not_found(tmp_path):
    with pytest.raises(FileNotFoundError):
        NoteBook.from_json(tmp_path / "missing.json")


def test_len(sample_notes):
    book = NoteBook(sample_notes)
    assert len(book) == 4


def test_str(sample_notes):
    book = NoteBook(sample_notes)
    assert "NoteBook" in str(book)


def test_call(sample_notes):
    book = NoteBook(sample_notes)
    result = book("идея для проекта")
    assert len(result) == 2


def test_iter(sample_notes):
    book = NoteBook(sample_notes)
    items = list(book)
    assert len(items) == 4


def test_find_duplicates(sample_notes):
    book = NoteBook(sample_notes)
    assert book.find_duplicates() == ["идея для проекта"]


def test_group_by_tag(sample_notes):
    book = NoteBook(sample_notes)
    groups = book.group_by_tag()
    assert groups["учеба"] == 3
    assert groups["дом"] == 1
    assert groups["python"] == 1


def test_stats(sample_notes):
    book = NoteBook(sample_notes)
    stats = book.stats()
    assert stats["total_notes"] == 4
    assert stats["duplicates"] == 1


def test_apply_filter(sample_notes):
    from notescli.factories import create_tag_filter
    book = NoteBook(sample_notes)
    book.apply_filter(create_tag_filter("учеба"))
    assert len(book) == 3
    assert len(book.history()) == 1