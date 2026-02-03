# Microdata Reporting Cli

**Тестовое задание**: CLI-утилита для генерации отчётов average-gdp по странам на основе CSV-файлов.

## Зависимости

Использовался poetry, линтеры: black, ruff, стандартные библиотеки + tabulate, библиотеки для тестирования.

Установка всех зависимостей: 
```bash
pip install -r requirements.txt

# Через Poetry:
poetry install
```
Установка зависимостей включая -dev: 
```bash
pip install -r requirements-dev.txt

# Через Poetry:
poetry install --with dev
```

---

## Пример запуска

```bash
python -m src.cli --files examples/economic1.csv examples/economic2.csv --report average-gdp

# Через Poetry:
poetry run python cli.py --files data/us.csv data/cn.csv --report average-gdp
```

---

## Скриншот запуска скрипта

<img width="1323" height="810" alt="image" src="https://github.com/user-attachments/assets/b07d46e9-b95d-4286-b71a-8b7eb6c4f1ef" />

---

## Тестирование

```bash
pytest --cov=src tests/

# Через Poetry:
poetry run pytest --cov=src tests/
```

---

## Покрытие тестами - 97%

<img width="2180" height="472" alt="image" src="https://github.com/user-attachments/assets/2ef79757-48e2-4809-9a46-3edc905250b1" />

---


