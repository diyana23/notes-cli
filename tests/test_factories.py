"""тесты фабрик-замыканий"""

from notescli.factories import (
    create_date_filter,
    create_keyword_search,
    create_pipeline,
    create_tag_filter,
)


def test_tag_filter_found(sample_notes):
    f = create_tag_filter("учеба")
    result = f(sample_notes)
    assert len(result) == 3


def test_tag_filter_not_found(sample_notes):
    f = create_tag_filter("нет такого")
    assert f(sample_notes) == []


def test_tag_filter_empty_input():
    f = create_tag_filter("учеба")
    assert f([]) == []


def test_tag_filter_case_insensitive(sample_notes):
    f = create_tag_filter("УЧЕБА")
    assert len(f(sample_notes)) == 3


def test_date_filter(sample_notes):
    f = create_date_filter("2025-01-01")
    result = f(sample_notes)
    assert len(result) == 2


def test_date_filter_empty(sample_notes):
    f = create_date_filter("2030-01-01")
    assert f(sample_notes) == []


def test_keyword_search_content(sample_notes):
    f = create_keyword_search("данных")
    assert len(f(sample_notes)) == 1


def test_keyword_search_title(sample_notes):
    f = create_keyword_search("рецепт")
    assert len(f(sample_notes)) == 1


def test_keyword_search_missing():
    f = create_keyword_search("xyz")
    assert f([{"title": "A", "content": "B", "tags": []}]) == []


def test_pipeline(sample_notes):
    f = create_pipeline([create_tag_filter("учеба"), create_date_filter("2025-01-01")])
    result = f(sample_notes)
    assert len(result) == 1


def test_pipeline_empty_filters(sample_notes):
    f = create_pipeline([])
    assert f(sample_notes) == sample_notes