# notes-cli - консольная утилита для управления заметками

Консольное приложение для хранения, поиска, фильтрации и анализа заметок.
Пользователь хранит заметки в JSON-файле, а утилита умеет фильтровать их по тегу,
дате и ключевому слову, находить дубликаты и строить статистику.

**Предметная область:** Система управления заметками.
**Автор:** Мельник Диана, группа ИТ-5
**Репозиторий:** https://github.com/diyana23/notes-cli

---

## Структура проекта


```text
notes-cli/
├── README.md
├── REPORT.md
├── LICENSE
├── requirements.txt
├── pytest.ini
├── .gitignore
├── main.py
├── data/
│   ├── notes.json
│   ├── output.json
│   └── app.log
├── src/
│   └── notescli/
│       ├── __init__.py
│       ├── logger.py
│       ├── factories/
│       │   ├── __init__.py
│       │   └── filters.py
│       ├── decorators/
│       │   ├── __init__.py
│       │   └── tools.py
│       ├── analyzers/
│       │   ├── __init__.py
│       │   └── notebook.py
│       └── pipeline/
│           ├── __init__.py
│           └── processor.py
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_factories.py
│   ├── test_analyzers.py
│   └── test_pipeline.py
└── examples/
    └── demo_usage.sh
```
---
## Примеры запуска

```bash
# 1. Статистика по всем заметкам
python main.py -i data/notes.json --mode stats

# 2. Фильтрация по тегу "учеба" и сохранение результата
python main.py -i data/notes.json --mode process --tag учеба -o data/output.json

# 3. Фильтрация по дате (не раньше 2025-01-01)
python main.py -i data/notes.json --mode process --after-date 2025-01-01 -o data/output.json

# 4. Анализ: дубликаты и группировка по тегам
python main.py -i data/notes.json --mode analyze

# 5. Поиск по ключевому слову с подробным выводом (DEBUG)
python main.py -i data/notes.json --mode analyze --keyword "проект" -v

# 6. Комбинация фильтров: тег "учеба" + дата >= 2025-01-01
python main.py -i data/notes.json --mode process --tag учеба --after-date 2025-01-01 -o data/output.json
```
---
## Формат входного файла

Входной файл - JSON. Каждая заметка имеет поля:

| Поле | Тип | Описание |
|---|---|---|
| `title` | `str` | заголовок заметки |
| `content` | `str` | текст заметки |
| `tags` | `list[str]` | список тегов |
| `created_at` | `str` | дата создания в формате `YYYY-MM-DD` |

Пример `data/notes.json`:

```json
[
  {
    "title": "идея для проекта",
    "content": "создать CLI-утилиту для анализа данных",
    "tags": ["учеба", "python"],
    "created_at": "2023-06-23"
  },
  {
    "title": "список книг",
    "content": "прочитать Капитанскую дочку и Мертвые души",
    "tags": ["учеба", "книги"],
    "created_at": "2024-03-25"
  },
  {
    "title": "рецепт",
    "content": "салат Цезарь: капуста, курица, соус, помидоры, сыр, сухари",
    "tags": ["дом", "кулинария"],
    "created_at": "2025-12-30"
  },
  {
    "title": "идея для проекта",
    "content": "дубликат по названию для проверки поиска дубликатов",
    "tags": ["учеба"],
    "created_at": "2026-02-28"
  }
]
```

Обоснование выбора формата: заметка - это запись с несколькими разнотипными полями
(строка, список строк, дата), поэтому выбран JSON: он поддерживает вложенность, читается человеком и стандартно обрабатывается в Python через модуль `json`.
---
## Аргументы CLI

| Аргумент | Короткий | Тип | Обязательный | Назначение |
|---|:---:|---|:---:|---|
| `--input` | `-i` | `str` | да | путь к входному JSON-файлу |
| `--output` | `-o` | `str` | нет | путь к выходному файлу (по умолчанию `data/output.json`) |
| `--mode` | `-m` | `str` | да | режим работы: `process` / `analyze` / `stats` |
| `--verbose` | `-v` | флаг | нет | подробный вывод (уровень DEBUG) |
| `--tag` | — | `str` | нет | фильтр по тегу (режим `process`) |
| `--after-date` | — | `str` | нет | фильтр по дате `YYYY-MM-DD` (режим `process`) |
| `--keyword` | — | `str` | нет | поиск по ключевому слову (режимы `process`/`analyze`) |
| `--help` | `-h` | флаг | нет | справка |

Коды выхода:

| Код | Значение |
|:---:|---|
| `0` | успех |
| `1` | ошибка входных данных (файл не найден, невалидный JSON) |
| `2` | ошибка аргументов (например, для `process` не указан ни один фильтр) |
| `3` | ошибка записи выходного файла |
---
## Как запустить тесты и профилирование

### Юнит-тесты

```bash
# Запустить все тесты
python -m pytest tests/ -v

# Запустить конкретный файл тестов
python -m pytest tests/test_factories.py -v

# Запустить один тест
python -m pytest tests/test_factories.py::test_tag_filter_found -v
```

Ожидаемый результат: все тесты проходят (29+ passed).

### Покрытие кода

```bash
# Запустить тесты с замером покрытия
coverage run -m pytest tests/

# Показать отчёт по покрытию
coverage report
```

Требование: покрытие ≥ 70%. В проекте 83%.

### Профилирование через cProfile

```bash
# Запустить утилиту под профилировщиком, отсортировать по накопленному времени
python -m cProfile -s cumulative main.py -i data/notes.json --mode process --tag учеба -o data/output.json

# Сохранить вывод в файл
python -m cProfile -s cumulative main.py -i data/notes.json --mode process --tag учеба -o data/output.json > profile.txt
```

В выводе — таблица с колонками `ncalls`, `tottime`, `percall`, `cumtime`, `percall`, `filename:lineno(function)`.

### Профилирование через timeit

```bash
# Замер фабрики create_tag_filter
python -m timeit -s "import sys; sys.path.insert(0, 'src'); from notescli.factories import create_tag_filter; import json; notes = json.load(open('data/notes.json', encoding='utf-8'))" "create_tag_filter('учеба')(notes)"

# Замер фабрики create_date_filter
python -m timeit -s "import sys; sys.path.insert(0, 'src'); from notescli.factories import create_date_filter; import json; notes = json.load(open('data/notes.json', encoding='utf-8'))" "create_date_filter('2025-01-01')(notes)"
```

Вывод: `200000 loops, best of 5: ... usec per loop` — среднее время одного вызова.

### Сравнение режимов по времени (Windows PowerShell)

```powershell
Measure-Command { python main.py -i data/notes.json --mode process --tag учеба -o data/output.json }
Measure-Command { python main.py -i data/notes.json --mode analyze }
Measure-Command { python main.py -i data/notes.json --mode stats }
```
