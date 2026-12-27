"""тесты класса Pipeline"""

from notescli.factories import create_date_filter, create_tag_filter
from notescli.pipeline import Pipeline


def test_pipeline_len(sample_notes):
    p = Pipeline([create_tag_filter("учеба")])
    assert len(p) == 1


def test_pipeline_process(sample_notes):
    p = Pipeline([create_tag_filter("учеба")])
    result = p.process(sample_notes)
    assert len(result) == 3


def test_pipeline_add(sample_notes):
    p = Pipeline()
    p.add(create_tag_filter("учеба"))
    p.add(create_date_filter("2025-01-01"))
    result = p.process(sample_notes)
    assert len(result) == 1


def test_pipeline_iter(sample_notes):
    p = Pipeline([create_tag_filter("учеба")])
    p.process(sample_notes)
    items = list(p)
    assert len(items) == 3


def test_pipeline_empty(sample_notes):
    p = Pipeline([])
    result = p.process(sample_notes)
    assert result == sample_notes


def test_pipeline_str(sample_notes):
    p = Pipeline([create_tag_filter("учеба")])
    p.process(sample_notes)
    assert "Pipeline" in str(p)