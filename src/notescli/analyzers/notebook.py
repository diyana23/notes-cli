"""класс NoteBook — анализатор заметок"""

import json
import logging
from collections import Counter
from pathlib import Path

logger = logging.getLogger("notescli")


class NoteBook:
    """коллекция заметок с методами анализа"""

    def __init__(self, notes=None):
        self._notes = list(notes) if notes else []
        self._history = []

    @classmethod
    def from_json(cls, path):
        """создать NoteBook из JSON-файла"""
        p = Path(path)
        with p.open("r", encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, list):
            raise ValueError("JSON должен содержать список заметок")
        logger.info(f"Загружено {len(data)} заметок из {p}")
        return cls(data)

    @classmethod
    def from_notes_list(cls, notes):
        """создать NoteBook из готового списка заметок"""
        logger.debug(f"Создание NoteBook из списка ({len(notes)} заметок)")
        return cls(notes)

    def __len__(self):
        return len(self._notes)

    def __str__(self):
        return f"NoteBook(заметок={len(self._notes)})"

    def __repr__(self):
        return f"NoteBook({self._notes!r})"

    def __call__(self, title):
        """найти заметки по точному названию"""
        result = []
        for n in self._notes:
            if n.get("title") == title:
                result.append(n)
        return result

    def __iter__(self):
        return iter(self._notes)

    def apply_filter(self, filter_func):
        """применить фильтр, сохранить историю"""
        self._notes = filter_func(self._notes)
        self._history.append(filter_func.__name__)
        return self

    def history(self):
        """вернуть список имён применённых фильтров"""
        return self._history

    def find_duplicates(self):
        """найти названия, встречающиеся более одного раза"""
        counter = Counter(n.get("title", "") for n in self._notes)
        dups = []
        for title, count in counter.items():
            if count > 1:
                dups.append(title)
        logger.info(f"Найдено дубликатов: {len(dups)}")
        return dups

    def group_by_tag(self):
        """посчитать количество заметок по тегам"""
        counter = Counter()
        for n in self._notes:
            for tag in n.get("tags", []):
                counter[tag] += 1
        return dict(counter)

    def stats(self):
        """сводная статистика"""
        tags = self.group_by_tag()
        return {
            "total_notes": len(self._notes),
            "unique_tags": len(tags),
            "duplicates": len(self.find_duplicates()),
        }

    def to_list(self):
        """вернуть копию списка заметок"""
        return list(self._notes)