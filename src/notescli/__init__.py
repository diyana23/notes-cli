"""notes-cli — консольная утилита для управления заметками."""

from .analyzers import NoteBook
from .decorators import cache_result, count_calls, log_calls, retry
from .factories import (
    create_date_filter,
    create_keyword_search,
    create_pipeline,
    create_tag_filter,
)
from .logger import setup_logging
from .pipeline import Pipeline

__version__ = "1.0.0"

__all__ = [
    "__version__",
    "NoteBook",
    "Pipeline",
    "setup_logging",
    "create_tag_filter",
    "create_date_filter",
    "create_keyword_search",
    "create_pipeline",
    "log_calls",
    "count_calls",
    "cache_result",
    "retry",
]