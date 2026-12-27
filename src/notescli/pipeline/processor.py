"""класс Pipeline — последовательная обработка заметок"""

import logging

logger = logging.getLogger("notescli")


class Pipeline:
    """конвейер последовательного применения фильтров к заметкам"""

    def __init__(self, filters=None):
        self._filters = list(filters) if filters else []
        self._result = []

    def add(self, filter_func):
        """добавить фильтр в конвейер"""
        self._filters.append(filter_func)
        return self

    def process(self, notes):
        """применить все фильтры по очереди"""
        result = list(notes)
        for i, f in enumerate(self._filters, start=1):
            before = len(result)
            result = f(result)
            logger.debug(f"Фильтр {i}/{len(self._filters)}: {before} -> {len(result)}")
        self._result = result
        logger.info(f"Конвейер обработал {len(notes)} заметок -> {len(result)}")
        return result

    def __iter__(self):
        return iter(self._result)

    def __len__(self):
        return len(self._filters)

    def __str__(self):
        return f"Pipeline(фильтров={len(self._filters)}, результат={len(self._result)})"