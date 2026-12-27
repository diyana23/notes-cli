#!/usr/bin/env bash
python main.py -i data/notes.json --mode process --tag работа -o data/output.json
python main.py -i data/notes.json --mode analyze --keyword проект -v
python main.py -i data/notes.json --mode stats
python main.py -i data/notes.json --mode process --after-date 2026-11-01 -o data/output.json