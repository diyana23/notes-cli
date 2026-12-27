"""настройка логирования для утилиты notes-cli"""

import logging
from pathlib import Path

def setup_logging(verbose=False, log_file="data/app.log"):
    """настроить логирование в консоль и файл

    Args:
        verbose: если True — уровень DEBUG, иначе INFO
        log_file: путь к файлу журнала

    Returns:
        Настроенный логгер
    """
    level = logging.DEBUG if verbose else logging.INFO

    log_path = Path(log_file)
    log_path.parent.mkdir(parents=True, exist_ok=True)

    logger = logging.getLogger("notescli")
    logger.setLevel(logging.DEBUG)
    logger.handlers.clear()

    formatter = logging.Formatter(
        "[%(asctime)s] [%(levelname)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    console_handler = logging.StreamHandler()
    console_handler.setLevel(level)
    console_handler.setFormatter(formatter)

    file_handler = logging.FileHandler(log_path, mode="a", encoding="utf-8")
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

    logger.debug(f"логирование настроено: level={level}, file={log_path}")
    return logger