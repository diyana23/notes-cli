"""декораторы для notes-cli"""

import functools
import logging

logger = logging.getLogger("notescli")


def log_calls(func):
    """логировать вызовы функции"""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        logger.debug(f"вызов '{func.__name__}' с аргументами {args} {kwargs}")
        result = func(*args, **kwargs)
        logger.debug(f"результат: {result}")
        return result

    return wrapper


def count_calls(func):
    """считать количество вызовов функции в атрибуте call_count"""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        return func(*args, **kwargs)

    wrapper.call_count = 0
    return wrapper


def cache_result(func):
    """кэшировать результат функции по аргументам"""

    cache = {}

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        key = (args, tuple(sorted(kwargs.items())))
        if key in cache:
            logger.debug(f"кэш-попадание для '{func.__name__}'")
            return cache[key]
        result = func(*args, **kwargs)
        cache[key] = result
        logger.debug(f"кэш-промах для '{func.__name__}', результат сохранён")
        return result

    wrapper.cache = cache
    return wrapper


def retry(times=3):
    """повторять вызов функции до times раз при исключении"""

    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None
            for i in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exception = e
                    logger.warning(f"попытка {i + 1}/{times} для '{func.__name__}' провалилась: {e}")
            raise last_exception

        return wrapper

    return decorator