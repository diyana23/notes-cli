"""общие фикстуры для тестов"""

import json
import pytest


@pytest.fixture
def sample_notes():
    return [
        {
            "title": "идея для проекта",
            "content": "создать CLI-утилиту для анализа данных",
            "tags": ["учеба", "python"],
            "created_at": "2023-06-23",
        },
        {
            "title": "список книг",
            "content": "прочитать Капитанскую дочку и Мертвые души",
            "tags": ["учеба", "книги"],
            "created_at": "2024-03-25",
        },
        {
            "title": "рецепт",
            "content": "салат Цезарь: капуста, курица, соус, помидоры, сыр, сухари",
            "tags": ["дом", "кулинария"],
            "created_at": "2025-12-30",
        },
        {
            "title": "идея для проекта",
            "content": "дубликат по названию для проверки поиска дубликатов",
            "tags": ["учеба"],
            "created_at": "2026-02-28",
        },
    ]


@pytest.fixture
def notes_file(tmp_path, sample_notes):
    p = tmp_path / "notes.json"
    p.write_text(json.dumps(sample_notes, ensure_ascii=False), encoding="utf-8")
    return p