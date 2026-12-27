#!/usr/bin/env python3
"""точка входа CLI утилиты notes-cli"""

import argparse
import json
import logging
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from notescli import (
    NoteBook,
    Pipeline,
    create_date_filter,
    create_keyword_search,
    create_tag_filter,
    setup_logging,
)

logger = logging.getLogger("notescli")


def build_parser():
    parser = argparse.ArgumentParser(
        prog="notes-cli",
        description="Консольная утилита для управления заметками."
    )
    parser.add_argument("-i", "--input", required=True, help="путь к входному JSON-файлу")
    parser.add_argument("-o", "--output", default="data/output.json", help="путь к выходному файлу")
    parser.add_argument(
        "-m", "--mode",
        required=True,
        choices=["process", "analyze", "stats"],
        help="режим работы"
    )
    parser.add_argument("-v", "--verbose", action="store_true", help="подробный вывод (DEBUG)")
    parser.add_argument("--tag", help="фильтр по тегу (режим process)")
    parser.add_argument("--after-date", help="фильтр по дате YYYY-MM-DD (режим process)")
    parser.add_argument("--keyword", help="поиск по ключевому слову (режим process/analyze)")
    return parser


def run_process(book, args):
    filters = []
    if args.tag:
        filters.append(create_tag_filter(args.tag))
    if args.after_date:
        filters.append(create_date_filter(args.after_date))
    if args.keyword:
        filters.append(create_keyword_search(args.keyword))

    if not filters:
        logger.error("Для режима process нужен хотя бы один фильтр (--tag/--after-date/--keyword)")
        return 2

    pipeline = Pipeline(filters)
    result = pipeline.process(book.to_list())

    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    try:
        with out.open("w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
    except OSError as exc:
        logger.error(f"Не удалось записать {out}: {exc}")
        return 3

    logger.info(f"Сохранено {len(result)} заметок в {out}")
    return 0


def run_analyze(book, args):
    dups = book.find_duplicates()
    groups = book.group_by_tag()
    logger.info(f"Дубликаты: {dups or 'нет'}")
    logger.info(f"Группировка по тегам: {groups}")

    if args.keyword:
        found = create_keyword_search(args.keyword)(book.to_list())
        logger.info(f"Найдено по ключевому слову '{args.keyword}': {len(found)}")

    return 0


def run_stats(book, args):
    stats = book.stats()
    logger.info(f"Статистика: {stats}")
    return 0


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)

    setup_logging(verbose=args.verbose)
    logger.info(f"Запуск notes-cli: mode={args.mode}, input={args.input}")

    in_path = Path(args.input)
    if not in_path.exists():
        logger.error(f"Входной файл не найден: {in_path}")
        return 1

    try:
        book = NoteBook.from_json(in_path)
    except (json.JSONDecodeError, ValueError) as exc:
        logger.error(f"Ошибка чтения входного файла: {exc}")
        return 1
    except OSError as exc:
        logger.error(f"Ошибка доступа к файлу: {exc}")
        return 1

    if args.mode == "process":
        return run_process(book, args)
    if args.mode == "analyze":
        return run_analyze(book, args)
    if args.mode == "stats":
        return run_stats(book, args)

    logger.error(f"Неизвестный режим: {args.mode}")
    return 2


if __name__ == "__main__":
    sys.exit(main())