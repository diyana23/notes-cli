### Итоговый проект: система управления заметками

> Разработка профессиональной консольной утилиты
> Курс «Программирование на Python»

---
### 1. Титульная часть

| Поле | Значение |
|---|---|
| Название проекта | `notes-cli` - консольная утилита для управления заметками |
| Предметная область | Система управления заметками (область №1) |
| Автор | Диана Мельник |
| Группа | ИТ-5 |
| Репозиторий | https://github.com/diyana23/notes-cli |
| Дата сдачи | 29.12.2026 |
| Версия | 1.0.0 |
---
## 2. Описание предметной области

### 2.1. Что делает проект

`notes-cli` - консольное приложение для хранения, поиска, фильтрации и анализа заметок. Пользователь хранит заметки в JSON-файле и может фильтровать их по тегу, дате создания и ключевому слову, искать дубликаты по названию, группировать по тегам и получать сводную статистику. Утилита предназначена для быстрой работы с личными заметками из терминала без графического интерфейса.

### 2.2. Какие данные обрабатываются

| Поле | Тип | Описание |
|---|---|---|
| `title` | `str` | заголовок заметки |
| `content` | `str` | текст заметки |
| `tags` | `list[str]` | список тегов |
| `created_at` | `str` | дата создания в формате `YYYY-MM-DD` |

Формат входного файла: `.json`.

Обоснование выбора формата: заметка - это запись с несколькими разнотипными полями (строка, список строк, дата), поэтому выбран JSON: он поддерживает вложенность (`tags` - список), читается человеком и стандартно обрабатывается в Python через модуль `json`.

### 2.3. Пример входных данных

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
---
## 3. Архитектура проекта

### 3.1. Структура каталогов

```text
notes-cli/
├── README.md
├── REPORT.md
├── LICENSE
├── requirements.txt
├── pytest.ini
├── .gitignore
├── main.py                  # точка входа CLI
├── data/
│   ├── notes.json           # пример входных данных (коммитится)
│   ├── output.json          # результат (в .gitignore)
│   └── app.log              # журнал (в .gitignore)
├── src/
│   └── notescli/
│       ├── __init__.py      # реэкспорт + __version__
│       ├── logger.py        # настройка логирования
│       ├── factories/
│       │   ├── __init__.py
│       │   └── filters.py   # фабрики-замыкания
│       ├── decorators/
│       │   ├── __init__.py
│       │   └── tools.py     # @log_calls, @count_calls, @cache_result, @retry
│       ├── analyzers/
│       │   ├── __init__.py
│       │   └── notebook.py  # класс NoteBook
│       └── pipeline/
│           ├── __init__.py
│           └── processor.py # класс Pipeline
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_factories.py
│   ├── test_analyzers.py
│   ├── test_pipeline.py
│   └── test_decorators.py
└── examples/
    └── demo_usage.sh
```

### 3.2. Описание модулей

| Модуль | Назначение | Связь с ЛР |
|---|---|:---:|
| `factories/` | Фабрики-замыкания для фильтрации заметок: `create_tag_filter`, `create_date_filter`, `create_keyword_search`, `create_pipeline` | ЛР 8 |
| `decorators/` | Декораторы: `@log_calls`, `@count_calls`, `@cache_result`, `@retry` | ЛР 8 |
| `analyzers/` | Класс `NoteBook` с магическими методами и `@classmethod` | ЛР 7, 9 |
| `pipeline/` | Класс `Pipeline` - последовательное применение фильтров | ЛР 8 |
| `logger.py` | Настройка логирования (консоль + файл) | ЛР 11 |
| `main.py` | CLI-интерфейс через `argparse` | ЛР 10 |
| `tests/` | Юнит-тесты (pytest) | ЛР 12 |

### 3.3. Реализованные компоненты

**Фабрики-замыкания:**
- `create_tag_filter(tag)` - фильтр по тегу (регистронезависимый);
- `create_date_filter(after_date)` - фильтр по дате создания (не раньше `after_date`);
- `create_keyword_search(keyword)` - поиск по ключевому слову в `title` или `content`;
- `create_pipeline(filters)` - конвейерная фабрика, объединяющая фильтры.

**Декораторы:**
- `@log_calls` - логирование вызовов функции (DEBUG);
- `@count_calls` - подсчёт вызовов в атрибуте `call_count`;
- `@cache_result` - кэширование результата по аргументам (новый декоратор, отличный от ЛР 8);
- `@retry(times=3)` - повтор вызова при исключении с логированием WARNING.

**Класс-методы:**
- `NoteBook.from_json(path)` - создание из JSON-файла;
- `NoteBook.from_notes_list(notes)` - создание из готового списка.

**Магические методы:**
- `__len__`, `__str__`, `__repr__`, `__call__`, `__iter__` у `NoteBook`;
- `__len__`, `__iter__`, `__str__` у `Pipeline`.

### 3.4. Аргументы CLI

| Аргумент | Короткий | Тип | Назначение |
|---|:---:|---|---|
| `--input` | `-i` | `str` | путь к входному файлу |
| `--output` | `-o` | `str` | путь к выходному файлу (по умолчанию `data/output.json`) |
| `--mode` | `-m` | `str` | режим работы (`process`/`analyze`/`stats`) |
| `--verbose` | `-v` | флаг | подробный вывод (DEBUG) |
| `--tag` | — | `str` | фильтр по тегу (режим `process`) |
| `--after-date` | — | `str` | фильтр по дате `YYYY-MM-DD` (режим `process`) |
| `--keyword` | — | `str` | поиск по ключевому слову (режимы `process`/`analyze`) |
---
## 4. Результаты тестирования

### 4.1. Сводка тестов

| Показатель | Значение |
|---|:---:|
| Всего тестов | 29 |
| Пройдено | 29 |
| Провалено | 0 |
| Покрытие кода | 83% |

### 4.2. Вывод запуска тестов

```
$ python -m pytest tests/ -v
=========================== test session starts ====================================
platform win32 -- Python 3.14.7, pytest-9.2.0, pluggy-1.7.0 -- C:\Users\Диана\Desktop\питончик ня\notes-cli\.venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\Диана\Desktop\питончик ня\notes-cli
configfile: pytest.ini
collected 29 items                                                                                                                                                                 

tests/test_analyzers.py::test_from_notes_list PASSED                         [  3%]
tests/test_analyzers.py::test_from_json PASSED                               [  6%]
tests/test_analyzers.py::test_from_json_invalid PASSED                       [ 10%]
tests/test_analyzers.py::test_from_json_not_found PASSED                     [ 13%]
tests/test_analyzers.py::test_len PASSED                                     [ 17%]
tests/test_analyzers.py::test_str PASSED                                     [ 20%]
tests/test_analyzers.py::test_call PASSED                                    [ 24%]
tests/test_analyzers.py::test_iter PASSED                                    [ 27%]
tests/test_analyzers.py::test_find_duplicates PASSED                         [ 31%]
tests/test_analyzers.py::test_group_by_tag PASSED                            [ 34%]
tests/test_analyzers.py::test_stats PASSED                                   [ 37%]
tests/test_analyzers.py::test_apply_filter PASSED                            [ 41%]
tests/test_factories.py::test_tag_filter_found PASSED                        [ 44%]
tests/test_factories.py::test_tag_filter_not_found PASSED                    [ 48%]
tests/test_factories.py::test_tag_filter_empty_input PASSED                  [ 51%]
tests/test_factories.py::test_tag_filter_case_insensitive PASSED             [ 55%]
tests/test_factories.py::test_date_filter PASSED                             [ 58%]
tests/test_factories.py::test_date_filter_empty PASSED                       [ 62%]
tests/test_factories.py::test_keyword_search_content PASSED                  [ 65%]
tests/test_factories.py::test_keyword_search_title PASSED                    [ 68%]
tests/test_factories.py::test_keyword_search_missing PASSED                  [ 72%]
tests/test_factories.py::test_pipeline PASSED                                [ 75%]
tests/test_factories.py::test_pipeline_empty_filters PASSED                  [ 79%]
tests/test_pipeline.py::test_pipeline_len PASSED                             [ 82%]
tests/test_pipeline.py::test_pipeline_process PASSED                         [ 86%]
tests/test_pipeline.py::test_pipeline_add PASSED                             [ 89%]
tests/test_pipeline.py::test_pipeline_iter PASSED                            [ 93%]
tests/test_pipeline.py::test_pipeline_empty PASSED                           [ 96%]
tests/test_pipeline.py::test_pipeline_str PASSED                             [100%]
   
============================== 29 passed in 0.09s ==================================
```

### 4.3. Отчёт о покрытии кода

```
$ coverage run -m pytest tests/
$ coverage report
Name                                  Stmts   Miss  Cover
---------------------------------------------------------
src\notescli\__init__.py                  7      0   100%
src\notescli\analyzers\__init__.py        2      0   100%
src\notescli\analyzers\notebook.py       61      2    97%
src\notescli\decorators\__init__.py       2      0   100%
src\notescli\decorators\tools.py         46     39    15%
src\notescli\factories\__init__.py        2      0   100%
src\notescli\factories\filters.py        41      0   100%
src\notescli\logger.py                   20     17    15%
src\notescli\pipeline\__init__.py         2      0   100%
src\notescli\pipeline\processor.py       24      0   100%
tests\__init__.py                         0      0   100%
tests\conftest.py                        10      0   100%
tests\test_analyzers.py                  50      0   100%
tests\test_factories.py                  37      0   100%
tests\test_pipeline.py                   28      0   100%
---------------------------------------------------------
TOTAL                                   332     58    83%
```

### 4.4. Что покрывают тесты

| Модуль | Количество тестов | Что проверяется |
|---|:---:|---|
| Фабрики (`test_factories.py`) | 11 | фильтрация по тегу, дате, ключевому слову; пустой ввод; регистронезависимость; конвейер |
| Класс-анализатор (`test_analyzers.py`) | 12 | `from_json`, `from_notes_list`, `__len__`, `__str__`, `__call__`, `__iter__`, дубликаты, группировка по тегам, статистика, `apply_filter` |
| Конвейер (`test_pipeline.py`) | 6 | `process`, `add`, `__len__`, `__iter__`, пустой конвейер, `__str__` |
| Граничные случаи | 5 | пустой список, несуществующий файл, невалидный JSON (не список), отсутствие совпадений, пустой конвейер |
---
## 5. Результаты профилирования

### 5.1. Профилирование через `cProfile`

Команда запуска:

```
python -m cProfile -s cumulative main.py -i data/notes.json --mode process --tag учеба -o data/output.json
```

Топ-5 функций по времени выполнения:

| Функция | Вызовов | Общее время (сек) |
|---|:---:|:---:|
| `builtins.exec` | 44/1 | 0.069 |
| `main.py:1(<module>)` | 1 | 0.069 |
| `importlib._bootstrap:1360(_find_and_load)` | 53/6 | 0.064 |
| `importlib._bootstrap:1308(_find_and_load_unlocked)` | 53/6 | 0.064 |
| `importlib._bootstrap:914(_load_unlocked)` | 47/6 | 0.060 |

### 5.2. Профилирование через `timeit`

| Функция | 1000 вызовов (сек) | Один вызов (мс) |
|---|:---:|:---:|
| `create_tag_filter("учеба")` | 0.00142 | 0.00142 |
| `create_date_filter("2025-01-01")` | 0.000817 | 0.000817 |

### 5.3. Сравнение режимов работы

| Режим | Время выполнения (мс) |
|---|:---:|
| `process` | 132.1117 |
| `analyze` | 129.2127 |
| `stats` | 136.139 |
---
## 6. Выводы

### 6.1. Что удалось

- Реализована модульная архитектура: 4 фабрики-замыкания (`create_tag_filter`, `create_date_filter`, `create_keyword_search`, `create_pipeline`), 4 декоратора (`@log_calls`, `@count_calls`, `@cache_result`, `@retry`), класс-анализатор `NoteBook` с магическими методами (`__len__`, `__str__`, `__repr__`, `__call__`, `__iter__`) и двумя `@classmethod` (`from_json`, `from_notes_list`), класс-конвейер `Pipeline`.
- Реализован CLI через `argparse` с тремя режимами (`process`, `analyze`, `stats`), обязательными аргументами `--input`/`--mode`, флагом `--verbose`, специфичными аргументами `--tag`, `--after-date`, `--keyword`. Работа с файлами через `pathlib`, обработка ошибок, коды выхода 0/1/2/3.
- Настроено логирование в консоль и файл `data/app.log` (уровни DEBUG/INFO/WARNING/ERROR, `--verbose` переключает DEBUG/INFO, файл пишется дозаписью `"a"`).
- Написаны юнит-тесты (pytest): 29 тестов, все проходят, покрытие кода 83% (требование ≥70% выполнено).
- Выполнено профилирование: `cProfile` (топ-5 функций), `timeit` (2 функции), сравнение режимов `process`/`analyze`/`stats`; сформулирована рекомендация по оптимизации.

### 6.2. Что не удалось / возникшие трудности

- Не добавлены отдельные тесты на декораторы и `logger.py`, поэтому покрытие `decorators/tools.py` и `logger.py` — 15%. Общее покрытие 83% это компенсирует, но при желании можно поднять до ~92%, добавив `tests/test_decorators.py`.
- Возникли трудности с импортами при структуре `src/`: pytest не видел пакет `notescli` без `pytest.ini` с `pythonpath = src`. Решено добавлением `pytest.ini`.
- При профилировании оказалось, что основное время занимают импорты при запуске процесса, а не алгоритмы фильтрации.
### 6.3. Что можно улучшить в будущем

- Добавить тесты на декораторы и логирование (`tests/test_decorators.py`) — поднять покрытие до ~92%.
- Добавить поддержку CSV на вход (сейчас только JSON).
- Настроить CI/CD через GitHub Actions (бонус +1.0) и оформить `pyproject.toml` для установки через `pip install -e .` (+0.5).
- Добавить индексацию заметок по тегам и кэширование результатов фильтрации через `@cache_result` при частых повторных запросах.
 ---
## Приложение А. Примеры запуска

```
python main.py -i data/notes.json --mode stats
python main.py -i data/notes.json --mode process --tag учеба -o data/output.json
python main.py -i data/notes.json --mode process --after-date 2025-01-01 -o data/output.json
python main.py -i data/notes.json --mode analyze --keyword "проект" -v
python main.py -i data/notes.json --mode process --tag учеба --after-date 2025-01-01 -o data/output.json
```

## Приложение Б. Пример содержимого `data/app.log`

```
[2026-12-28 01:19:09] [INFO] Запуск notes-cli: mode=process, input=data/notes.json
[2026-12-28 01:19:09] [INFO] Загружено 4 заметок из data/notes.json
[2026-12-28 01:19:09] [INFO] Конвейер обработал 4 заметок -> 3
[2026-12-28 01:19:09] [INFO] Сохранено 3 заметок в data/output.json
[2026-12-28 01:19:27] [INFO] Запуск notes-cli: mode=analyze, input=data/notes.json
[2026-12-28 01:19:27] [INFO] Найдено дубликатов: 1
[2026-12-28 01:19:27] [INFO] Дубликаты: ['идея для проекта']
[2026-12-28 01:19:42] [INFO] Статистика: {'total_notes': 4, 'unique_tags': 5, 'duplicates': 1}
```

## Приложение В. История коммитов

```
* cde9435 (HEAD -> feature/docs, origin/main, main, feature/tests) test: add unit tests and pytest config
* 391fe02 test: add unit tests for factories, analyzer and pipeline
* 5451094 (origin/feature/cli, feature/cli) feat: add CLI with argparse, modes and error handling
* 70ddd08 (origin/feature/pipeline, feature/pipeline) feat: add Pipeline processor with iteration support
* fb58f8f (origin/feature/analyzers, feature/analyzers) feat: add NoteBook analyzer with magic methods and classmethods
* fca3a97 (origin/feature/decorators, feature/decorators) feat: add logging, counting, caching and retry decorators
* 2e5ea76 (origin/feature/factories, feature/factories) feat: implement factory closures for note filtering
* 137f4a1 (origin/feature/logger, feature/logger) feat: add logging setup with console and file handlers
* fcffe7f chore: initial project structure

```
---
*Отчёт подготовлен в рамках итогового проекта курса «Программирование на Python».*
---