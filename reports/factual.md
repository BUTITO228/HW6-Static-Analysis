# Static analysis — factual report

Python 3.11.9 on Windows

## Black

Command: `python -m black --check --diff src tests`

Exit code: **0**

````text
All done! ✨ 🍰 ✨
16 files would be left unchanged.

````

## Flake8

Command: `python -m flake8 src --extend-ignore=CCR001`

Exit code: **0**

````text

````

## Cognitive complexity

Command: `python -m flake8 src --select=CCR001 --max-cognitive-complexity=7`

Exit code: **0**

````text

````

## Pyrefly

Command: `pyrefly check`

Exit code: **0**

````text
 INFO Checking project configured at `HW6_prepared\pyrefly.toml`
 INFO 0 errors

````

## Vulture

Command: `python -m vulture src vulture_whitelist.py`

Exit code: **0**

````text

````

## Bandit

Command: `python -m bandit -r src`

Exit code: **0**

````text
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.11.9
Run started:2026-12-11 23:07:37.051058+00:00

Test results:
	No issues identified.

Code scanned:
	Total lines of code: 594
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 3

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
Files skipped (0):

````

## Pytest

Command: `python -m pytest -q`

Exit code: **0**

````text
.......................................................................  [100%]
71 passed in 15.44s

````

## Vulture tests — diagnostic

Command: `python -m vulture tests`

Exit code: **3**

````text
tests\ru\hse\client\TestServerClientSystem.py:30: unused method 'server_for_tests' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:23: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:46: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:90: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:124: unused attribute 'side_effect' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:165: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:168: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:194: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:197: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:233: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:236: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:416: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:419: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:42: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:87: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:139: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:174: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:175: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:216: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:265: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:307: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:24: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:55: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:80: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:83: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:107: unused attribute 'side_effect' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:138: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:141: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:196: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:199: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:227: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:230: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:258: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:261: unused attribute 'side_effect' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:24: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:27: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:51: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:54: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:57: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:99: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:102: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:138: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:141: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:165: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:168: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:171: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:196: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:199: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:202: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:237: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:240: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:243: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:246: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:286: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:289: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:324: unused attribute 'side_effect' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:328: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:329: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:332: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:363: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:366: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:399: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:402: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:405: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:431: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:434: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:437: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:440: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:466: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:469: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:472: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:505: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:508: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:511: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:514: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:552: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:555: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:593: unused attribute 'side_effect' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:597: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:600: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:601: unused attribute 'return_value' (60% confidence)

````

## Bandit tests — diagnostic

Command: `python -m bandit -r tests`

Exit code: **1**

````text
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.11.9
Run started:2026-12-11 23:07:54.585269+00:00

Test results:
>> Issue: [B404:blacklist] Consider possible security implications associated with the subprocess module.
   Severity: Low   Confidence: High
   CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_imports.html#b404-import-subprocess
   Location: tests\ru\hse\client\TestServerClientSystem.py:5:0
4	from pathlib import Path
5	from subprocess import PIPE, STDOUT, Popen, TimeoutExpired
6	from uuid import uuid4

--------------------------------------------------
>> Issue: [B603:subprocess_without_shell_equals_true] subprocess call - check for execution of untrusted input.
   Severity: Low   Confidence: High
   CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b603_subprocess_without_shell_equals_true.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:45:17
44	        with log_path.open("wb") as log:
45	            with Popen(
46	                [str(Path(java).resolve()), "-jar", str(jar_path)],
47	                cwd=work_dir,
48	                stdin=PIPE,
49	                stdout=log,
50	                stderr=STDOUT,
51	                text=True,
52	            ) as process:
53	                try:

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:86:8
85	        # assert
86	        assert account is not None
87	        assert isinstance(account.active_session, int)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:87:8
86	        assert account is not None
87	        assert isinstance(account.active_session, int)
88	        assert account.active_session >= 0

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:88:8
87	        assert isinstance(account.active_session, int)
88	        assert account.active_session >= 0
89	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:103:8
102	        # assert
103	        assert account is not None
104	        assert isinstance(account.active_session, int)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:104:8
103	        assert account is not None
104	        assert isinstance(account.active_session, int)
105	        assert account.active_session >= 0

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:105:8
104	        assert isinstance(account.active_session, int)
105	        assert account.active_session >= 0
106	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:19:27
18	        correct_login = "user"
19	        correct_password = "somePassword"
20	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:34:8
33	        # assert
34	        assert account is not None, "Account is null after succeed login"
35	        assert account.active_session == correct_session, "Account session is incorrect"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:35:8
34	        assert account is not None, "Account is null after succeed login"
35	        assert account.active_session == correct_session, "Account session is incorrect"
36	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:36:8
35	        assert account.active_session == correct_session, "Account session is incorrect"
36	        assert (
37	            len(account_manager.get_exceptions()) == 0
38	        ), "Exceptions should be empty after successful login"
39	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'wrongPassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:43:29
42	        correct_login = "user"
43	        incorrect_password = "wrongPassword"  # Исправлено: должно отличаться от корректного пароля в коде Java (в оригинале оба были somePassword)
44	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:63:8
62	        # assert
63	        assert (
64	            account is None
65	        ), "Account is not null after login with invalid credentials"
66	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:66:8
65	        ), "Account is not null after login with invalid credentials"
66	        assert (
67	            len(exceptions) == 1
68	        ), "AccountManager contains 0 or >1 exceptions after incorrect credentials login"
69	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:72:12
71	            response = exc.response
72	            assert (
73	                response.code == OperationResponse.NO_USER_INCORRECT_PASSWORD
74	            ), "Response code is not INCORRECT CREDENTIALS after incorrect credentials call for login"
75	            assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:75:12
74	            ), "Response code is not INCORRECT CREDENTIALS after incorrect credentials call for login"
75	            assert (
76	                response.body is None
77	            ), "Response body is not null after incorrect credentials call of login"
78	        else:

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:86:29
85	        correct_login = "user"
86	        incorrect_password = "somePassword"
87	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:103:8
102	        # Asserts
103	        assert (
104	            account is None
105	        ), "Account не должен быть создан при уже существующей авторизации"
106	        assert len(exceptions) == 1, "Количество ошибок должно быть ровно 1"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:106:8
105	        ), "Account не должен быть создан при уже существующей авторизации"
106	        assert len(exceptions) == 1, "Количество ошибок должно быть ровно 1"
107	        assert isinstance(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:107:8
106	        assert len(exceptions) == 1, "Количество ошибок должно быть ровно 1"
107	        assert isinstance(
108	            exc, OperationException
109	        ), "Исключение должно быть типа OperationException"
110	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:110:8
109	        ), "Исключение должно быть типа OperationException"
110	        assert (
111	            exc.response.body == correct_session
112	        ), f"Session_id в ответе отличается от {correct_session}"
113	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:113:8
112	        ), f"Session_id в ответе отличается от {correct_session}"
113	        assert (
114	            exc.response.code == OperationResponse.ALREADY_LOGGED
115	        ), "Неверный код ошибки ALREADY_LOGGED"
116	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:120:29
119	        correct_login = "user"
120	        incorrect_password = "somePassword"
121	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:141:8
140	        # Asserts аналогичны предыдущему тесту с поправкой на локальный кеш:
141	        assert (
142	            account is None
143	        ), "Account is not null after already logged state from local cache for login"
144	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:144:8
143	        ), "Account is not null after already logged state from local cache for login"
144	        assert (
145	            len(exceptions) == 1
146	        ), "AccountManager contains 0 or >1 errors after already logged state from local cache for login"
147	        assert isinstance(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:147:8
146	        ), "AccountManager contains 0 or >1 errors after already logged state from local cache for login"
147	        assert isinstance(
148	            exc, OperationException
149	        ), "Response is null after already logged state from local cache for login"
150	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:150:8
149	        ), "Response is null after already logged state from local cache for login"
150	        assert (
151	            exc.response.body == correct_session
152	        ), "Response body is equal to already logged session after already logged state from local cache for login"
153	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:153:8
152	        ), "Response body is equal to already logged session after already logged state from local cache for login"
153	        assert (
154	            exc.response.code == OperationResponse.ALREADY_LOGGED
155	        ), "Response code is not ALREADY LOGGED after already logged state from local cache for login"
156	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:161:27
160	        correct_login = "user"
161	        correct_password = "somePassword"
162	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:180:8
179	        # assert
180	        assert (
181	            logout_result is True
182	        ), "False returned after succeed call of logout on correct state and credentials"
183	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:183:8
182	        ), "False returned after succeed call of logout on correct state and credentials"
183	        assert (
184	            len(account_manager.get_exceptions()) == 0
185	        ), "Exceptions happens during succeed call of logout on correct state and credentials"
186	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:190:27
189	        correct_login = "user"
190	        correct_password = "somePassword"
191	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:210:8
209	        # assert
210	        assert (
211	            logout_result is False
212	        ), "Logout result is true for not_logged code from remote server during logout"
213	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:213:8
212	        ), "Logout result is true for not_logged code from remote server during logout"
213	        assert (
214	            len(account_manager.get_exceptions()) == 1
215	        ), "There are 0 or >1 exceptions for not_logged code from remote server during logout"
216	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:216:8
215	        ), "There are 0 or >1 exceptions for not_logged code from remote server during logout"
216	        assert (
217	            exc.response is not None
218	        ), "Response is null for not_logged code from remote server during logout"
219	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:219:8
218	        ), "Response is null for not_logged code from remote server during logout"
219	        assert (
220	            exc.response.body is None
221	        ), "Response body is null for NOT LOGGED not_logged code from remote server during logout"
222	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:222:8
221	        ), "Response body is null for NOT LOGGED not_logged code from remote server during logout"
222	        assert (
223	            exc.response.code == OperationResponse.NOT_LOGGED
224	        ), "Response code is not NOT LOGGED not_logged code from remote server during logout"
225	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:229:27
228	        correct_login = "user"
229	        correct_password = "somePassword"
230	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:250:8
249	        # assert
250	        assert (
251	            logout_result is False
252	        ), "Logout result is true for logout call with no account in cache"
253	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:253:8
252	        ), "Logout result is true for logout call with no account in cache"
253	        assert (
254	            len(account_manager.get_exceptions()) == 1
255	        ), "There are 0 or >1 exceptions for logout call with no account in cache"
256	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:256:8
255	        ), "There are 0 or >1 exceptions for logout call with no account in cache"
256	        assert (
257	            exc.response is not None
258	        ), "Response is null for logout call with no account in cache"
259	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:259:8
258	        ), "Response is null for logout call with no account in cache"
259	        assert (
260	            exc.response.body is None
261	        ), "Response body is not null for logout call with no account in cache"
262	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:262:8
261	        ), "Response body is not null for logout call with no account in cache"
262	        assert (
263	            exc.response.code == OperationResponse.NOT_LOGGED
264	        ), "Response code is not NOT LOGGED for logout call with no account in cache"
265	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:274:8
273	        exc = excinfo.value
274	        assert (
275	            exc is not None
276	        ), "Exception is null after account manager init with first null argument"
277	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:277:8
276	        ), "Exception is null after account manager init with first null argument"
277	        assert (
278	            exc.response is not None
279	        ), "Exception response is null after account manager init with first null argument"
280	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:280:8
279	        ), "Exception response is null after account manager init with first null argument"
280	        assert (
281	            exc.response.code == OperationResponse.NULL_ARGUMENT
282	        ), "Exception response code is not NULL ARGUMENT after account manager init with first null argument"
283	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:283:8
282	        ), "Exception response code is not NULL ARGUMENT after account manager init with first null argument"
283	        assert (
284	            exc.response.body is None
285	        ), "Exception response body is not null after account manager init with first null argument"
286	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:294:8
293	        exc = excinfo.value
294	        assert (
295	            exc is not None
296	        ), "Exception is null after account manager init with second null argument"
297	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:297:8
296	        ), "Exception is null after account manager init with second null argument"
297	        assert (
298	            exc.response is not None
299	        ), "Exception response is null after account manager init with second null argument"
300	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:300:8
299	        ), "Exception response is null after account manager init with second null argument"
300	        assert (
301	            exc.response.code == OperationResponse.NULL_ARGUMENT
302	        ), "Exception response code is not NULL ARGUMENT after account manager init with second null argument"
303	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:303:8
302	        ), "Exception response code is not NULL ARGUMENT after account manager init with second null argument"
303	        assert (
304	            exc.response.body is None
305	        ), "Exception response body is not null after account manager init with second null argument"
306	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:314:8
313	        exc = excinfo.value
314	        assert (
315	            exc is not None
316	        ), "Exception is null after account manager init with both null arguments"
317	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:317:8
316	        ), "Exception is null after account manager init with both null arguments"
317	        assert (
318	            exc.response is not None
319	        ), "Exception response is null after account manager init with both null arguments"
320	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:320:8
319	        ), "Exception response is null after account manager init with both null arguments"
320	        assert (
321	            exc.response.code == OperationResponse.NULL_ARGUMENT
322	        ), "Exception response code is not NULL ARGUMENT after account manager init with both null arguments"
323	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:323:8
322	        ), "Exception response code is not NULL ARGUMENT after account manager init with both null arguments"
323	        assert (
324	            exc.response.body is None
325	        ), "Exception response body is not null after account manager init with both null arguments"
326	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:340:8
339	        # Assert
340	        assert (
341	            account is None
342	        ), "Account is not null after login call with first null argument"
343	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:343:8
342	        ), "Account is not null after login call with first null argument"
343	        assert (
344	            len(exceptions) == 1
345	        ), "There are 0 or >1 exceptions after login call with first null argument"
346	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:346:8
345	        ), "There are 0 or >1 exceptions after login call with first null argument"
346	        assert (
347	            exc.response is not None
348	        ), "Exception response is null after login call with first null argument"
349	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:349:8
348	        ), "Exception response is null after login call with first null argument"
349	        assert (
350	            exc.response.code == OperationResponse.NULL_ARGUMENT
351	        ), "Exception response code is not NULL ARGUMENT after login call with first null argument"
352	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:352:8
351	        ), "Exception response code is not NULL ARGUMENT after login call with first null argument"
352	        assert (
353	            exc.response.body is None
354	        ), "Exception response body is not null after login call with first null argument"
355	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:366:8
365	        # assert
366	        assert (
367	            account is None
368	        ), "Account is not null after login call with second null argument"
369	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:369:8
368	        ), "Account is not null after login call with second null argument"
369	        assert (
370	            len(exceptions) == 1
371	        ), "There are 0 or >1 exceptions after login call with second null argument"
372	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:372:8
371	        ), "There are 0 or >1 exceptions after login call with second null argument"
372	        assert (
373	            exc.response is not None
374	        ), "Exception response is null after login call with second null argument"
375	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:375:8
374	        ), "Exception response is null after login call with second null argument"
375	        assert (
376	            exc.response.code == OperationResponse.NULL_ARGUMENT
377	        ), "Exception response code is not NULL ARGUMENT after login call with second null argument"
378	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:378:8
377	        ), "Exception response code is not NULL ARGUMENT after login call with second null argument"
378	        assert (
379	            exc.response.body is None
380	        ), "Exception response body is not null after login call with second null argument"
381	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:392:8
391	        # assert
392	        assert (
393	            not logout_result
394	        ), "Logout result is true after logout call with null argument"
395	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:395:8
394	        ), "Logout result is true after logout call with null argument"
395	        assert (
396	            len(exceptions) == 1
397	        ), "There are 0 or >1 exceptions after logout call with null argument"
398	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:398:8
397	        ), "There are 0 or >1 exceptions after logout call with null argument"
398	        assert (
399	            exc.response is not None
400	        ), "Exception response is null after logout call with null argument"
401	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:401:8
400	        ), "Exception response is null after logout call with null argument"
401	        assert (
402	            exc.response.code == OperationResponse.NULL_ARGUMENT
403	        ), "Exception response code is not NULL ARGUMENT after logout call with null argument"
404	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:404:8
403	        ), "Exception response code is not NULL ARGUMENT after logout call with null argument"
404	        assert (
405	            exc.response.body is None
406	        ), "Exception response body is not null after logout call with null argument"
407	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:411:27
410	        correct_login = "user"
411	        correct_password = "somePassword"
412	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:434:8
433	        # assert
434	        assert (
435	            not logout_result
436	        ), "logout result is true for logout call with server answer INCORRECT SESSION"
437	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:437:8
436	        ), "logout result is true for logout call with server answer INCORRECT SESSION"
437	        assert (
438	            len(exceptions) == 1
439	        ), "There are 0 or >1 exceptions for logout call with server answer INCORRECT SESSION"
440	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:440:8
439	        ), "There are 0 or >1 exceptions for logout call with server answer INCORRECT SESSION"
440	        assert (
441	            exc.response is not None
442	        ), "Exception response is null for logout call with server answer INCORRECT SESSION"
443	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:443:8
442	        ), "Exception response is null for logout call with server answer INCORRECT SESSION"
443	        assert (
444	            exc.response.code == OperationResponse.INCORRECT_SESSION
445	        ), "Exception response code is not INCORRECT SESSION for logout call with server answer INCORRECT SESSION"
446	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:446:8
445	        ), "Exception response code is not INCORRECT SESSION for logout call with server answer INCORRECT SESSION"
446	        assert (
447	            exc.response.body is None
448	        ), "Exception response body is not null for logout call with server answer INCORRECT SESSION"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:27:8
26	        # assert
27	        assert (
28	            response is not None
29	        ), "Deposit function return is null for connection error"
30	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:30:8
29	        ), "Deposit function return is null for connection error"
30	        assert (
31	            response.code == OperationResponse.CONNECTION_ERROR
32	        ), "Error code incorrect during deposit"
33	        assert response.body is None, "Body should be null for connection error"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:33:8
32	        ), "Error code incorrect during deposit"
33	        assert response.body is None, "Body should be null for connection error"
34	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:57:8
56	        # assert
57	        assert response is not None, "Response is null for correct deposit"
58	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:58:8
57	        assert response is not None, "Response is null for correct deposit"
58	        assert (
59	            response.code == OperationResponse.SUCCEED
60	        ), "Response code is not succeed for correct deposit"
61	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:61:8
60	        ), "Response code is not succeed for correct deposit"
61	        assert (
62	            response.body is not None
63	        ), "Response data field is null for correct deposit"
64	        assert isinstance(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:64:8
63	        ), "Response data field is null for correct deposit"
64	        assert isinstance(
65	            response.body, float
66	        ), "Response data field value has incorrect type for correct deposit"
67	        assert math.isclose(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:67:8
66	        ), "Response data field value has incorrect type for correct deposit"
67	        assert math.isclose(
68	            response.body, delta_correct, rel_tol=1e-3
69	        ), "Returned balance after correct deposit is not equal to value added by deposit"
70	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:99:8
98	        code_message = OperationResponse.code_to_error_message(exception_code)
99	        assert (
100	            response is not None
101	        ), f"Response is null on deposit with system code({code_message})"
102	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:102:8
101	        ), f"Response is null on deposit with system code({code_message})"
102	        assert (
103	            response.code == exception_code
104	        ), f"Response return value is not expected system code for incorrect deposit ({code_message})"
105	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:105:8
104	        ), f"Response return value is not expected system code for incorrect deposit ({code_message})"
105	        assert (
106	            response.body is None
107	        ), f"Reponse data field is not null for server code where it needs to be so({code_message})"
108	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:121:8
120	        # assert
121	        assert (
122	            response is not None
123	        ), "Response is not null for withdraw on not connected account"
124	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:124:8
123	        ), "Response is not null for withdraw on not connected account"
124	        assert (
125	            response.code == OperationResponse.CONNECTION_ERROR
126	        ), "Response code is not connection error for not connected account and withdraw call"
127	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:127:8
126	        ), "Response code is not connection error for not connected account and withdraw call"
127	        assert (
128	            response.body is None
129	        ), "Response code is not null for withdraw on not connected account"
130	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:152:8
151	        # Assert
152	        assert response is not None, "Response is null for too-much call on withdraw"
153	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:153:8
152	        assert response is not None, "Response is null for too-much call on withdraw"
153	        assert (
154	            response.code == OperationResponse.NO_MONEY
155	        ), "Response code is not NO_MONEY for too-much withdraw call"
156	        assert math.isclose(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:156:8
155	        ), "Response code is not NO_MONEY for too-much withdraw call"
156	        assert math.isclose(
157	            response.body, init_balance, rel_tol=1e-3
158	        ), "Response data is not a start balance for NO_MONEY on too-much withdraw"
159	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:187:8
186	        # assert
187	        assert response is not None, "Response is null for correct withdraw"
188	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:188:8
187	        assert response is not None, "Response is null for correct withdraw"
188	        assert (
189	            response.code == OperationResponse.SUCCEED
190	        ), "Response code is not Succeed for correct withdraw"
191	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:191:8
190	        ), "Response code is not Succeed for correct withdraw"
191	        assert (
192	            response.body is not None
193	        ), "Response data is null when it needs to be not-null for correct withdraw"
194	        assert isinstance(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:194:8
193	        ), "Response data is null when it needs to be not-null for correct withdraw"
194	        assert isinstance(
195	            response.body, float
196	        ), "Response data type is not Double as expected for correct withdraw"
197	        assert math.isclose(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:197:8
196	        ), "Response data type is not Double as expected for correct withdraw"
197	        assert math.isclose(
198	            response.body, delta_correct_deposit - delta_correct_withdraw, rel_tol=1e-3
199	        ), "Withdraw result is not equal to deposit-withdraw for correct withdraw"
200	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:227:8
226	        # assert
227	        assert (
228	            response is not None
229	        ), f"Response is null for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
230	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:230:8
229	        ), f"Response is null for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
230	        assert (
231	            response.code == exception_code
232	        ), f"Response code is not equal to server code for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
233	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:233:8
232	        ), f"Response code is not equal to server code for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
233	        assert (
234	            response.body is None
235	        ), f"Withdraw result body not null for server code {OperationResponse.code_to_error_message(exception_code)}"
236	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:248:8
247	        # assert
248	        assert (
249	            response is not None
250	        ), "Response is null for getBalance on not connected account"
251	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:251:8
250	        ), "Response is null for getBalance on not connected account"
251	        assert (
252	            response.code == OperationResponse.CONNECTION_ERROR
253	        ), "Expected CONNECTION_ERROR but got Connection error in getBalance test"
254	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:254:8
253	        ), "Expected CONNECTION_ERROR but got Connection error in getBalance test"
254	        assert (
255	            response.body is None
256	        ), "Response data body should be None when no dataSource initialized"
257	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:277:8
276	
277	        assert response is not None, "Response is null for correct getBalance"
278	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:278:8
277	        assert response is not None, "Response is null for correct getBalance"
278	        assert (
279	            response.code == OperationResponse.SUCCEED
280	        ), "Response code is not succeed for correct getBalance"
281	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:281:8
280	        ), "Response code is not succeed for correct getBalance"
281	        assert (
282	            response.body is not None
283	        ), "Response data is null where it needs to be not null for correct getBalance"
284	        assert isinstance(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:284:8
283	        ), "Response data is null where it needs to be not null for correct getBalance"
284	        assert isinstance(
285	            response.body, float
286	        ), "Response data have incorrect type for correct getBalance"
287	        assert math.isclose(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:287:8
286	        ), "Response data have incorrect type for correct getBalance"
287	        assert math.isclose(
288	            response.body, init_balance, rel_tol=1e-3
289	        ), "Response data is not equal to balance according to correct getBalance"
290	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:318:8
317	        # assert
318	        assert (
319	            response is not None
320	        ), f"Response is null for getBalance with server code {OperationResponse.code_to_error_message(exception_code)}"
321	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:321:8
320	        ), f"Response is null for getBalance with server code {OperationResponse.code_to_error_message(exception_code)}"
321	        assert (
322	            response.code == exception_code
323	        ), f"Response code is not equal to server code for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
324	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:324:8
323	        ), f"Response code is not equal to server code for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
324	        assert (
325	            response.body is None
326	        ), f"Response data is not null for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
327	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:336:8
335	        # assert
336	        assert (
337	            correct_login == account.get_login()
338	        ), "account login is not equal to passed throw constructor"

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:20:27
19	        correct_login = "someLogin"
20	        correct_password = "somePassword"
21	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:35:8
34	        # assert
35	        assert account is not None, "Account is null after succeed login"
36	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:36:8
35	        assert account is not None, "Account is null after succeed login"
36	        assert (
37	            account.active_session == session_id
38	        ), "Active session incorrect after correct login"
39	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:51:27
50	        correct_login = "someLogin"
51	        correct_password = "somePassword"
52	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:69:8
68	        # assert
69	        assert (
70	            excinfo.value.response.code == exception_code
71	        ), "Exception code is not relevant to server answer"
72	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:76:27
75	        correct_login = "someLogin"
76	        correct_password = "somePassword"
77	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:96:8
95	        # assert
96	        assert (
97	            a is not None
98	        ), "Login - logout - login sequence needs to be succeed but it is not"
99	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:103:27
102	        correct_login = "someLogin"
103	        correct_password = "somePassword"
104	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:126:8
125	        exc = excinfo.value
126	        assert (
127	            exc.response.code == OperationResponse.ALREADY_LOGGED
128	        ), "Logout failed after succeed local login"
129	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:134:27
133	        correct_login = "someLogin"
134	        correct_password = "somePassword"
135	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:156:8
155	        # assert
156	        assert (
157	            exc is not None
158	        ), "server returned not logged logout is not resulted by non-empty exeption"
159	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:159:8
158	        ), "server returned not logged logout is not resulted by non-empty exeption"
159	        assert (
160	            exc.response is not None
161	        ), "server returned not logged logout causes null response"
162	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:162:8
161	        ), "server returned not logged logout causes null response"
162	        assert (
163	            exc.response.code == OperationResponse.NOT_LOGGED
164	        ), "server returned not logged logout causes non NOT LOGGER return code"
165	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:181:8
180	        exc = exc_info.value
181	        assert (
182	            exc is not None
183	        ), "not logged logout is not resulted by non-empty exeption"
184	        assert exc.response is not None, "not logged logout causes null response"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:184:8
183	        ), "not logged logout is not resulted by non-empty exeption"
184	        assert exc.response is not None, "not logged logout causes null response"
185	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:185:8
184	        assert exc.response is not None, "not logged logout causes null response"
185	        assert (
186	            exc.response.code == OperationResponse.NOT_LOGGED
187	        ), "not logged logout causes non NOT LOGGER return code"
188	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:192:27
191	        correct_login = "someLogin"
192	        correct_password = "somePassword"
193	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:211:8
210	        # assert
211	        assert result is True, "Logout not succeed but it tends to be so"
212	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:223:27
222	        correct_login = "someLogin"
223	        correct_password = "somePassword"
224	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:244:8
243	        exc = exc_info.value
244	        assert (
245	            exc.response is not None
246	        ), "Exception responce object is null after incorrect login"
247	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:247:8
246	        ), "Exception responce object is null after incorrect login"
247	        assert (
248	            exc.response.code == exception_code
249	        ), "Exception code is not relevant to server answer"
250	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:254:27
253	        correct_login = "someLogin"
254	        correct_password = "somePassword"
255	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:278:8
277	        # assert
278	        assert (
279	            exc is not None
280	        ), "second attempt logout is not resulted by non-empty exeption"
281	        assert exc.response is not None, "second attempt logout causes null response"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:281:8
280	        ), "second attempt logout is not resulted by non-empty exeption"
281	        assert exc.response is not None, "second attempt logout causes null response"
282	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:282:8
281	        assert exc.response is not None, "second attempt logout causes null response"
282	        assert (
283	            exc.response.code == OperationResponse.NOT_LOGGED
284	        ), "second attempt logout causes non NOT LOGGER return code"

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:19:27
18	        correct_login = "someLogin"
19	        correct_password = "somePassword"
20	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:41:8
40	        # assert (сохраняем оригинальный текст)
41	        assert start_balance == ret_balance, "Start balance not equal to expected one"
42	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:46:27
45	        correct_login = "someLogin"
46	        correct_password = "somePassword"
47	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:76:8
75	        # assert (сохраняем оригинальный текст)
76	        assert (
77	            exc.response is not None
78	        ), "Exception responce is null during incorrect getBalance"
79	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:79:8
78	        ), "Exception responce is null during incorrect getBalance"
79	        assert (
80	            exc.response.code == OperationResponse.NOT_LOGGED
81	        ), "Exception code is not relevant to server answer during incorrect getBalance"
82	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:94:27
93	        correct_login = "someLogin"
94	        correct_password = "somePassword"
95	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:123:8
122	        )  # сохраняем оригинальное имя метода codeToErrorMessage как есть
123	        assert (
124	            exc.response is not None
125	        ), f"Exception responce is null during exceptio({error_message}) on getBalance"
126	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:126:8
125	        ), f"Exception responce is null during exceptio({error_message}) on getBalance"
126	        assert (
127	            exc.response.code == exception_code
128	        ), f"Exception code is not relevant to server answer during exceptio({error_message}) on getBalance"
129	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:133:27
132	        correct_login = "someLogin"
133	        correct_password = "somePassword"
134	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:153:8
152	        # assert
153	        assert (
154	            ret_balance == delta_correct_deposit
155	        ), "returned balance after correct deposit not equal to expected one"
156	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:160:27
159	        correct_login = "someLogin"
160	        correct_password = "somePassword"
161	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:184:8
183	        # assert
184	        assert (
185	            ret_balance == delta_correct_deposit
186	        ), "getBalance after correct deposit not equal to expected one"
187	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:191:27
190	        correct_login = "someLogin"
191	        correct_password = "somePassword"
192	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:221:8
220	        # assert
221	        assert (
222	            exc.response is not None
223	        ), "Exception responce is null for exception on incorrect deposit"
224	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:224:8
223	        ), "Exception responce is null for exception on incorrect deposit"
224	        assert (
225	            exc.response.code == OperationResponse.NOT_LOGGED
226	        ), "Exception code is not relevant to server answer for exception on incorrect deposit"
227	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:231:27
230	        correct_login = "someLogin"
231	        correct_password = "somePassword"
232	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:266:8
265	        # assert
266	        assert (
267	            start_balance == balance_after
268	        ), "After not logged deposit balance was changed"
269	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:281:27
280	        correct_login = "someLogin"
281	        correct_password = "somePassword"
282	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:303:8
302	        # assert
303	        assert (
304	            exception_code == exc.response.code
305	        ), "Exception code is not relevant to server answer"
306	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:318:27
317	        correct_login = "someLogin"
318	        correct_password = "somePassword"
319	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:350:8
349	        # assert
350	        assert (
351	            start_balance == balance_after_deposit
352	        ), "After unsucceed not logged deposit balance was changed"
353	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:357:27
356	        correct_login = "someLogin"
357	        correct_password = "somePassword"
358	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:380:8
379	        # assert
380	        assert (
381	            exception.response is not None
382	        ), "Response is null for no-money call of withdraw"
383	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:383:8
382	        ), "Response is null for no-money call of withdraw"
383	        assert (
384	            exception.response.code == OperationResponse.NO_MONEY
385	        ), "Return code is not NO MONEY for no-money call of withdraw"
386	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:386:8
385	        ), "Return code is not NO MONEY for no-money call of withdraw"
386	        assert (
387	            exception.response.body == initial_balance
388	        ), "Response body does not contain initial balance for no-money call of withdraw"
389	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:393:27
392	        correct_login = "someLogin"
393	        correct_password = "somePassword"
394	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:418:8
417	        # assert
418	        assert (
419	            actual_balance == deposit_amount - withdraw_amount
420	        ), "Incorrect balance after successful withdraw"
421	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:425:27
424	        correct_login = "someLogin"
425	        correct_password = "somePassword"
426	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:454:8
453	        # assert (сохранён оригинальный assert-текст)
454	        assert ret_balance == (
455	            delta_deposit - delta_withdraw
456	        ), "getBalance after correct withdraw not equal to expected one"
457	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:461:27
460	        correct_login = "someLogin"
461	        correct_password = "somePassword"
462	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:489:8
488	        # assert
489	        assert (
490	            exc.response is not None
491	        ), 'Exception responce is null after exception("+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+") for withdraw'
492	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:492:8
491	        ), 'Exception responce is null after exception("+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+") for withdraw'
492	        assert (
493	            exc.response.code == OperationResponse.NOT_LOGGED
494	        ), 'Exception code is not relevant to server answer after exception("+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+") for withdraw'
495	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:499:27
498	        correct_login = "someLogin"
499	        correct_password = "somePassword"
500	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:532:8
531	        # assert
532	        assert (
533	            balance_after == start_balance
534	        ), "After not logged withdraw balance was changed"
535	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:547:27
546	        correct_login = "someLogin"
547	        correct_password = "somePassword"
548	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:569:8
568	        # assert
569	        assert (
570	            exc.response is not None
571	        ), f"Exception response is null for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
572	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:572:8
571	        ), f"Exception response is null for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
572	        assert (
573	            exc.response.code == exception_code
574	        ), f"Exception code is not relevant to server answer for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
575	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:587:27
586	        correct_login = "someLogin"
587	        correct_password = "somePassword"
588	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:619:8
618	        # assert
619	        assert (
620	            balance_after_withdraw == start_balance
621	        ), "After not logged withdraw the balance was changed"

--------------------------------------------------

Code scanned:
	Total lines of code: 1300
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 0

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 178
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 32
		High: 146
Files skipped (0):

````

## Summary

| Check | Exit code | Required |
|---|---:|---|
| Black | 0 | yes |
| Flake8 | 0 | yes |
| Cognitive complexity | 0 | yes |
| Pyrefly | 0 | yes |
| Vulture | 0 | yes |
| Bandit | 0 | yes |
| Pytest | 0 | yes |
| Vulture tests — diagnostic | 3 | diagnostic |
| Bandit tests — diagnostic | 1 | diagnostic |
