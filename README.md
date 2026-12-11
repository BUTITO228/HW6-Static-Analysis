# ДЗ №6. Статический анализ и CI

Проект содержит Python-клиент для учебного банковского API, тесты pytest и Java-сервер для системных сценариев регистрации и повторного входа.

## Локальный запуск в Windows PowerShell

Нужны Python 3.11 или 3.12 и Java 21 в `PATH`. GitHub Actions использует Python 3.12. Системные тесты запускают сервер на `127.0.0.1:7000` и создают базу во временном каталоге pytest. Для проверки с уже запущенным учебным сервером можно задать его адрес в `SERVER_URL`.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
java -version
.\.venv\Scripts\python.exe scripts/run_checks.py
```

С Python 3.11 окружение можно создать через `py -3.11 -m venv .venv` или вызвав `python.exe` из каталога установки Python 3.11. Для форматирования после правок выполни `.\.venv\Scripts\python.exe -m black src tests`.

Скрипт последовательно запускает Black, Flake8, Flake8 Cognitive Complexity с порогом 7, Pyrefly, Vulture, Bandit и полный pytest. Затем он запускает Vulture и Bandit для `tests` и сохраняет вывод вместе с фактическими кодами возврата в `reports/factual.md`.

## Отчёты

- [Исходный прогон](reports/before.md) снят с распакованного `Task 6.zip`. Для повторения используй `scripts/run_checks.py --root <путь-к-исходному-проекту> --output reports/before.md`.
- [Промежуточный прогон](reports/prepared-before.md) фиксирует состояние перед этой доработкой.
- [Итоговый локальный прогон](reports/factual.md) содержит полный вывод всех проверок.
- [Фактический отчёт GitHub Actions](reports/github-actions-factual.md) скачан из артефакта `static-analysis-report`.
- [Аналитический отчёт](reports/analytical.md) описывает исправления, исключения и диагностику тестов.

## GitHub Actions и сдача

Workflow `Static analysis and tests` запускается на `push` и `pull_request`. Отчёт текущего запуска появляется в сводке job и в артефакте `static-analysis-report`. [Успешный запуск с приложенным отчётом](https://github.com/BUTITO228/HW6-Static-Analysis/actions/runs/48897856491)

Адрес публичного репозитория указан в [`GitHubURL.txt`](GitHubURL.txt). В сдаваемый архив входят исходники, тесты, серверные JAR, настройки и отчёты. `.venv`, `.git`, кеши и локальная база исключены.
