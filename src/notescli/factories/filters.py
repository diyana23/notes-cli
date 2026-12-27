"""фабрики-замыкания для фильтрации заметок"""

from typing import Callable, List

Note = dict
FilterFunc = Callable[[List[Note]], List[Note]]

def create_tag_filter(tag: str) -> FilterFunc:
    """создать фильтр по тегу"""
    tag_lower = tag.lower()

    def filter_func(notes: List[Note]) -> List[Note]:
        result = []
        for note in notes:
            tags = note.get("tags", [])
            for t in tags:
                if t.lower() == tag_lower:
                    result.append(note)
                    break
        return result

    return filter_func


def create_date_filter(after_date: str) -> FilterFunc:
    """создать фильтр по дате создания"""

    def filter_func(notes: List[Note]) -> List[Note]:
        result = []
        for note in notes:
            if note.get("created_at", "") >= after_date:
                result.append(note)
        return result

    return filter_func


def create_keyword_search(keyword: str) -> FilterFunc:
    """создать поиск по ключевому слову в заголовке или содержимом"""
    kw = keyword.lower()

    def filter_func(notes: List[Note]) -> List[Note]:
        result = []
        for note in notes:
            title = note.get("title", "").lower()
            content = note.get("content", "").lower()
            if kw in title or kw in content:
                result.append(note)
        return result

    return filter_func


def create_pipeline(filters: List[FilterFunc]) -> FilterFunc:
    """объединить несколько фильтров в один конвейер"""

    def pipeline_func(notes: List[Note]) -> List[Note]:
        result = list(notes)
        for f in filters:
            result = f(result)
        return result

    return pipeline_func