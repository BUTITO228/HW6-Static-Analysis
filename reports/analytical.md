# ДЗ №6. Аналитический отчёт

## Исходные материалы и результаты

Требования взяты из `Task 6.docx`. Исходный `Task 6.zip` из папки загрузок распакован в отдельный временный каталог вне рабочего проекта. SHA-256 архива `84a7a2aa5be8a093801d93ea0c3b35072cbbac4478111eeedfc7cd2ebb4aab45`. Соседний `HW6_prepared.zip` совпадал с рабочей папкой до начала доработки. Прогоны выполнены в `.venv` на Windows с Python 3.11.9 и Eclipse Temurin 21.0.13.1.

| Проверка | [Оригинал](before.md) | [Подготовленная версия](prepared-before.md) | [Итоговый локальный прогон](factual.md) |
|---|---:|---:|---:|
| Black | 123 | 1 | 0 |
| Flake8 | 1 | 1 | 0 |
| Flake8 Cognitive Complexity | 1 | 0 | 0 |
| Pyrefly | 1 | 0, одно предупреждение | 0, без предупреждений |
| Vulture для `src` | 3 | 0 | 0 |
| Bandit для `src` | 1 | 1 | 0 |
| pytest | 2, четыре ошибки сбора | 0, 71 тест | 0, 71 тест |
| Vulture для `tests` | 3, 117 замечаний | 3, 117 замечаний | 3, 81 замечание |
| Bandit для `tests` | 1, 182 замечания | 1, 182 замечания | 1, 178 замечаний |

Исходный прогон получен командой `python scripts/run_checks.py --root <путь к распакованному Task6-original> --output reports/before.md`. Затем `python -m black src tests` отформатировал 11 файлов подготовленного проекта. Повторный запуск всей цепочки подтвердил, что после форматирования единственным обязательным шагом с ненулевым кодом оставался Bandit. После исправления замечаний цепочка `python scripts/run_checks.py` запущена снова. В отчётах сохранены точные команды, консольный вывод и фактические коды возврата.

## Форматирование, синтаксис и сложность

- В оригинале `client/AccountManager.py:97` функция `call_register` оказалась вне класса, а следующая декларация метода на строке 117 вызвала `IndentationError`. Black сообщил, что не может построить AST (`123`), Flake8 показал `E999`, а pytest остановился на четырёх ошибках импорта. В подготовленной версии метод возвращён в класс, выровнены отступы соседних методов. В финальном прогоне Black сообщает `16 files would be left unchanged`, сбор тестов проходит полностью. [Вывод до](before.md#black) · [после](factual.md#black)
- Flake8 по оригиналу указал `F401` для `string` в `Account.py:1`, для `Optional`, `Union`, `javaobj`, `JavaInt` в `OperationResponse.py:3, 5, 9`, для `closing` и `urlencode` в `client/ApiClient.py:1–2`. Лишние импорты удалены. Для `F821` удалены бесполезная генерация `_private_key` с неопределённым `random` (`Account.py:15`) и некорректная ветка с неопределённым `timeout` (`client/ApiClient.py:31`). Black и переписывание затронутых выражений устранили `E203`, `E302`, `E303`, `E305`, `W292`, `W293` и длинные строки `E501`. `.flake8` задаёт длину 88 символов в соответствии с Black. Команда `python -m flake8 src --extend-ignore=CCR001` проверяет остальные правила, `CCR001` запускается отдельной командой. [Вывод до](before.md#flake8) · [перед форматированием](prepared-before.md#flake8) · [после](factual.md#flake8)
- `python -m flake8 src --select=CCR001 --max-cognitive-complexity=7` обнаружил `withdraw`, `deposit`, `get_balance` в `Account.py:25, 49, 69` со сложностью 11, 8, 9 и `from_string` в `OperationResponse.py:56` со сложностью 8. `Account._normalize_response` обрабатывает общий набор правил, а методы передают свои допустимые коды. Например, `NO_MONEY` с числовым остатком обрабатывается для `withdraw`. `from_string` разбивает сообщение максимум на три части, чтобы сохранить разделители в теле, и передаёт режимы 1, 2 и 3 в `_decode_body`. В `AccountManager` ранние возвраты и общие методы `_save_account`, `_record_error` и `_auth_result` уменьшают вложенность `register` и `login` и сохраняют наборы кодов для каждой операции. Итоговый запуск не выдаёт `CCR001`. [Вывод до](before.md#cognitive-complexity) · [после](factual.md#cognitive-complexity)

## Pyrefly

`pyrefly check` использует `pyrefly.toml`, побайтово совпадающий с конфигурацией из оригинального архива. Pyrefly 1.5.3 показал 39 ошибок в оригинале и `INFO 0 errors` в финальной версии. В подготовленной версии был `untyped-import` для `requests` в `client/ApiClient.py:6`. Пакет `types-requests==2.32.4.20260324` добавляет типы для ветки Requests 2.32. В `requirements-dev.txt` зафиксированы проверенные версии Pyrefly, Vulture, Bandit и библиотеки расчёта когнитивной сложности, чтобы обновления этих инструментов не меняли результат между запусками. [Вывод до](before.md#pyrefly) · [после](factual.md#pyrefly)

| Исходные строки и диагностика | Исправление |
|---|---|
| `Account.py:15, 17` — `unknown-name`, `unsupported-operation` | Удалены вычисления неиспользуемого `_private_key`, в том числе присваивание строки элементу `list[None]`. Сессия и источник данных получили аннотации с `None`. |
| `OperationResponse.py:103, 114` — `not-callable`, `bad-function-definition` | `__str__` возвращает сформированную строку. Удалён неиспользуемый метод `helper_function` с некорректной сигнатурой. Предопределённые ответы объявлены как `ClassVar[OperationResponse]`. |
| `client/AccountManager.py:42–184` — `parse-error`, `missing-attribute`, `bad-return` | Восстановлены границы класса. Методы преобразования серверных ответов возвращают `OperationResponse` на всех ветках. Из `Optional` извлекается проверенное значение перед вызовом источника авторизации. |
| `client/AccountManager.py:65, 94, 174` — `bad-argument-count`, `missing-argument`, `unexpected-keyword` | `OperationException` принимает один `OperationResponse`. Код и тело ответа передаются в конструктор `OperationResponse`. Конструктор исключения также инициализирует базовый класс. |
| `client/ApiClient.py:31, 33, 41` — `unknown-name`, `bad-argument-type`, `bad-override-param-name` | Удалены ветка с `timeout` и вызов `time.sleep("5")`. Имя параметра `deposit` согласовано с интерфейсом (`balance`), ключ `amount` сохранён в JSON. |
| `client/Client.py:20, 23, 37, 40, 55, 56, 58` — `missing-attribute` | После восстановления методов `AccountManager` клиент снова видит `get_exceptions` и `logout`. `get_exceptions` возвращает типизированную копию списка, поддерживающую срезы. |

## Vulture для `src`

В оригинале `python -m vulture src` пропустил разбор `AccountManager.py` из-за сломанных отступов и, в частности, отметил класс `Account` и часть его методов как неиспользуемые. После восстановления импортов и вызовов эти сообщения исчезли. Реальный мёртвый код удалён. Это `Account.py:60` после `return`, постоянное условие `OperationResponse.py:70`, `helper_function` с недостижимым `print` на строках 114–117, лишние импорты и дублирующий `ApiClient.ping_server` на строке 93. `retry_count`, отмеченный в `ApiClient.py:96` и `IAuthorizationSource.py:20`, теперь участвует в расчёте числа запросов ping. [Вывод до](before.md#vulture) · [после](factual.md#vulture)

Для финального `python -m vulture src vulture_whitelist.py` поочерёдно удалялась каждая запись из временной копии whitelist. Без любой оставшейся записи Vulture возвращает `3` и указывает соответствующий символ в `src`, с полным списком возвращает `0`. Удалены `OperationException.to_result_string` и отдельное выражение `Client`, поскольку они не меняли результат проверки. Ссылки на `Client.get_account_manager` достаточно, чтобы Vulture увидел и класс `Client`.

| Оставшаяся запись | Итоговые строки | Причина сохранения |
|---|---|---|
| `Client.get_account_manager` | `Client.py:16` | Метод возвращает менеджер и доступен внешним вызывающим и тестам. |
| `ApiClient.ping` | `ApiClient.py:60`, `IAuthorizationSource.py:19` | Публичная операция проверки доступности хоста, объявленная в интерфейсе. |
| `OperationResponse.ACCOUNT_MANAGER_RESPONSE` | `OperationResponse.py:25, 124` | Именованный готовый ответ `ALREADY_LOGGED`. |
| `OperationResponse.NO_USER_INCORRECT_PASSWORD_RESPONSE` | `OperationResponse.py:26, 127` | Именованный готовый ответ для ошибки учётных данных. |
| `OperationResponse.UNDEFINED_ERROR_RESPONSE` | `OperationResponse.py:27, 130` | Именованный готовый ответ для неопределённой ошибки. |
| `OperationResponse.INCORRECT_SESSION_RESPONSE` | `OperationResponse.py:29, 136` | Именованный готовый ответ для неверной сессии. |
| `OperationResponse.SUCCEED_RESPONSE` | `OperationResponse.py:30, 139` | Именованный готовый ответ об успехе без тела. |
| `OperationResponse.NO_MONEY_RESPONSE` | `OperationResponse.py:31, 140` | Именованный готовый ответ о недостатке средств. |
| `OperationResponse.ENCODING_ERROR_RESPONSE` | `OperationResponse.py:32, 143` | Именованный готовый ответ об ошибке кодирования. |
| `OperationResponse.ALREADY_INITIATED_RESPONSE` | `OperationResponse.py:33, 146` | Именованный готовый ответ о повторной инициализации. |
| `OperationResponse.NULL_ARGUMENT_EXCEPTION` | `OperationResponse.py:34, 149` | Именованный готовый ответ о недопустимом аргументе. Сохранено историческое имя API. |

## Bandit для `src`

`python -m bandit -r src` в оригинале выявил 12 замечаний. Файл `AccountManager.py` не был разобран. Подготовленный проект уже разбирался полностью и показал `B107` для значения `password=""` по умолчанию. Финальный скан сообщает `No issues identified` и `Files skipped (0)`. [Вывод до](before.md#bandit) · [промежуточный](prepared-before.md#bandit) · [после](factual.md#bandit)

| Код и исходная строка | Исправление |
|---|---|
| `B311`, `Account.py:15` | Удалена генерация неиспользуемого ключа с `random.Random`. |
| `B113`, `ApiClient.py:25, 49, 69, 81, 105, 125` | Все шесть HTTP-операций используют `_post` с `timeout=10`. |
| `B501`, `ApiClient.py:53` | Удалено `verify=False`. HTTPS-запросы используют проверку сертификатов Requests по умолчанию. |
| `B602`, `ApiClient.py:94, 97` | Дублирующий метод удалён. Оставшийся `ping` запускает системную команду списком аргументов с ограничением времени. На Windows используется `System32/ping.exe`, на POSIX поиск ограничен системными каталогами. |
| `B107`, подготовленный `AccountManager.py:23` | `get_encoded_password` принимает `None` по умолчанию. Пропущенное или пустое значение по-прежнему даёт `None`, а непустое кодируется прежним способом. |

Контрольный `python -m bandit --ignore-nosec -r src` вернул `1` и ровно три предупреждения из таблицы. В обычном прогоне действуют только эти три адресные директивы. Причины вынесены в отдельные комментарии, чтобы Bandit разбирал в `nosec` только идентификаторы правил.

| Директива | Обоснование |
|---|---|
| `B403` в `OperationResponse.py:4` | `pickle` используется только для `dumps` в существующем исходящем формате режима 2. Входящий ответ этого режима читает `javaobj` из Java-сериализации. |
| `B404` в `ApiClient.py:7` | Единственное применение `subprocess` в модуле — системный ping. |
| `B603` в `ApiClient.py:75` | Утилита запускается без shell. Хост валидируется до запуска и начинается с буквы или цифры, поэтому не интерпретируется как опция. Число запросов преобразуется из `int` и ограничено снизу, процесс ограничен таймаутом. |

## Диагностика `tests`

### Vulture

`python -m vulture tests` в оригинале показал 117 замечаний. Из них 84 относятся к автоматической фикстуре `server_for_tests` и атрибутам `return_value` и `side_effect`, которые читает `unittest.mock` при вызове имитируемых методов. В финале Vulture с уверенностью 60% отмечает одну фикстуру на `TestServerClientSystem.py:30`, 75 записей `return_value` и пять записей `side_effect`. Три дублирующих присваивания `return_value` для повторного входа удалены, поскольку они задавали тот же ответ до первого вызова мока. [Вывод до](before.md#vulture-tests--diagnostic) · [после](factual.md#vulture-tests--diagnostic)

| Файл в `tests/ru/hse/client` | Строки оригинала и исправление |
|---|---|
| `TestServerlessAccountManagerAuth.py` | Удалены `encoded_password` на 21, 133, 157, 185, 318, `encodedIncorrect` на 43, 76, 101 и `manager` на 212. Их значения не читались. |
| `TestServerlessClientIntegrationAuth.py` | Удалён `encoded_password` на 23, 48, 68, 92, 118, 144, 165, 190, 214. На 148 исправлено имя поля сессии, чтобы тест задавал `active_session` у аккаунта вне кеша менеджера. Проверка `NOT_LOGGED` сохранена. |
| `TestServerlessClientIntegrationData.py` | Удалён `encoded_password` на 22, 44, 78, 107, 129, 153, 184, 223, 253, 339, 371, 400, 437, 471. Моки получали заданные ответы и не использовали вычисления. |

Дополнительный `python -m flake8 tests --select=F401,F541,F841` помог найти переменные, чьи имена встречались в других тестах. Удалены лишние `data_source`, `delta_correct_deposit`, три `init_balance`, три `start_balance`, три привязки `as _` для исключений и импорты, ставшие ненужными. У строкового сообщения без подстановки снят префикс `f`. Повторный запуск этой диагностики завершился с кодом `0`.

### Bandit

`python -m bandit -r tests` запускается со всеми правилами. В исходной тестовой фикстуре `B607` указывал на запуск `java` по короткому имени (`TestServerClientSystem.py:35`), `B110` отмечал широкие `except ...: pass` на строках 53 и 65, а `B311` указывал на `randint` для логинов на строках 73 и 87. Теперь фикстура находит Java до запуска, вызывает исполняемый файл по абсолютному пути и обрабатывает истечение таймаута при остановке. Для учётных записей используются UUID, чтобы повторные запуски не конфликтовали по логину. База и лог Java создаются во временном каталоге pytest. Готовность подтверждается HTTP-ответом сервера, а при сбое запуска выводится его лог. [Вывод до](before.md#bandit-tests--diagnostic) · [после](factual.md#bandit-tests--diagnostic)

| Итоговый код | Количество | Объяснение |
|---|---:|---|
| `B101` | 144 | `assert` — механизм проверок pytest. По файлам `TestServerClientSystem`, `TestServerlessAccountManagerAuth`, `TestServerlessAccountModuleData`, `TestServerlessClientIntegrationAuth`, `TestServerlessClientIntegrationData` соответственно 6, 61, 37, 17 и 23 строки. |
| `B105` | 32 | Строки `somePassword` и `wrongPassword` — синтетические значения для моков, без реальных секретов. По файлам `TestServerlessAccountManagerAuth`, `TestServerlessClientIntegrationAuth`, `TestServerlessClientIntegrationData` соответственно 8, 8 и 16 строк. |
| `B404` | 1 | `TestServerClientSystem.py:5` импортирует `subprocess` для управления локальной JVM. |
| `B603` | 1 | `TestServerClientSystem.py:45` запускает найденный файл Java с локальным `HomeTask04Java.jar`, списком аргументов и без shell. |

Обе диагностики тестов сохраняют ненулевые коды и полный вывод. Для `tests` нет whitelist, `nosec` или отключённых правил.

## Полный pytest и CI

`python -m pytest -q` в финальной цепочке выполнил **71 тест** без пропусков. Отдельный `python -m pytest -vv tests/ru/hse/client/TestServerClientSystem.py` подтвердил успешную регистрацию и повторный вход через Java 21. Сервер использует сессию `0` как допустимый идентификатор. Поэтому проверки требуют целое неотрицательное значение, а клиент различает `0` и `None`. Исторические логи `local-unit-tests.txt` и `local-all-tests.txt` получены до установки `javaobj-py3` и фиксируют промежуточную работу. [Полный итоговый вывод pytest](factual.md#pytest)

Workflow `.github/workflows/static-analysis.yml` подписан на `push` и `pull_request`, устанавливает Python 3.12, Java 21 и зависимости. Скрипт выполняет все проверки последовательно, выводит их логи в Action и Markdown, передаёт отчёт в `GITHUB_STEP_SUMMARY` и возвращает `1` при ненулевом коде обязательной проверки. Локальный запуск скрипта вернул `1` на оригинале и `0` на финальном проекте. Сводка в обоих случаях побайтово совпала с отчётом. Шаг загрузки с `if: always()` читает файл текущего запуска из временного каталога runner и сохраняет его как `static-analysis-report`.

Репозиторий опубликован по адресу из `GitHubURL.txt`. В опубликованных локальных логах заменены абсолютные пути рабочей папки и профиля Windows. Команды, сообщения анализаторов и коды возврата сохранены.

Первый запуск на GitHub прошёл и показал предупреждения об устаревших версиях Actions с Node.js 20. `checkout`, `setup-python` и `upload-artifact` обновлены до `v7`, а `setup-java` до `v6`. После обновления проверен новый запуск на коммите `77c329520cd2b0ca0f3fac0fc56b8012e4cfff6e`. [Первый запуск](https://github.com/BUTITO228/HW6-Static-Analysis/actions/runs/48897566382) · [Запуск после обновления](https://github.com/BUTITO228/HW6-Static-Analysis/actions/runs/48897856491)

В запуске после обновления все шесть анализаторов и pytest вернули `0` на Linux с Python 3.12 и Java 21. Прошёл 71 тест, включая регистрацию и повторный вход через Java-сервер. Vulture и Bandit для `tests` вернули диагностические коды `3` и `1`. Подлинный Markdown из артефакта `static-analysis-report` приложен без изменений. [Отчёт GitHub Actions](github-actions-factual.md)
