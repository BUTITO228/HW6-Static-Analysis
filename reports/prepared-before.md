# Static analysis — factual report

## Black

Command: `'HW6_prepared\.venv\Scripts\python.exe' -m black --check --diff src tests`

Exit code: **1**

````text
--- HW6_prepared\tests\ru\hse\client\TestServerlessAccountManagerAuth.py	2026-09-23 11:04:36+00:00
+++ HW6_prepared\tests\ru\hse\client\TestServerlessAccountManagerAuth.py	2026-12-11 23:01:15.825622+00:00
@@ -13,183 +13,245 @@
     def setup_method(self):
         self.data_source = mock.create_autospec(IAccountDataSource)
         self.auth_source = mock.create_autospec(IAuthorizationSource)
 
     def test_login_success(self):
-        #arrange
+        # arrange
         correct_login = "user"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(
-            correct_password)  # Предположим, что метод существует в классе или импортирован
-        correct_session = 1
-
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, correct_session)
-
-        #arrange_2
-        account_manager = AccountManager(self.auth_source, self.data_source)
-
-        #act
+            correct_password
+        )  # Предположим, что метод существует в классе или импортирован
+        correct_session = 1
+
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, correct_session
+        )
+
+        # arrange_2
+        account_manager = AccountManager(self.auth_source, self.data_source)
+
+        # act
         account = account_manager.login(correct_login, correct_password)
 
-        #assert
+        # assert
         assert account is not None, "Account is null after succeed login"
         assert account.active_session == correct_session, "Account session is incorrect"
-        assert len(account_manager.get_exceptions()) == 0, "Exceptions should be empty after successful login"
+        assert (
+            len(account_manager.get_exceptions()) == 0
+        ), "Exceptions should be empty after successful login"
 
     def test_call_login_invalid_credentials(self):
-        #arrange
+        # arrange
         correct_login = "user"
         incorrect_password = "wrongPassword"  # Исправлено: должно отличаться от корректного пароля в коде Java (в оригинале оба были somePassword)
-        encodedIncorrect = AccountManager.get_encoded_password(incorrect_password) if hasattr(AccountManager,
-                                                                                              'get_encoded_password') else ""
-
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.NO_USER_INCORRECT_PASSWORD, None)
-
-        #arrange_2
-        account_manager = AccountManager(self.auth_source, self.data_source)
-
-        #act
+        encodedIncorrect = (
+            AccountManager.get_encoded_password(incorrect_password)
+            if hasattr(AccountManager, "get_encoded_password")
+            else ""
+        )
+
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.NO_USER_INCORRECT_PASSWORD, None
+        )
+
+        # arrange_2
+        account_manager = AccountManager(self.auth_source, self.data_source)
+
+        # act
         account = account_manager.login(correct_login, incorrect_password)
         exceptions = account_manager.get_exceptions()
 
         if exceptions:
             exc = exceptions[0]
         else:
             exc = None
 
-        #assert
-        assert account is None, "Account is not null after login with invalid credentials"
-        assert len(exceptions) == 1, "AccountManager contains 0 or >1 exceptions after incorrect credentials login"
+        # assert
+        assert (
+            account is None
+        ), "Account is not null after login with invalid credentials"
+        assert (
+            len(exceptions) == 1
+        ), "AccountManager contains 0 or >1 exceptions after incorrect credentials login"
 
         if exc and isinstance(exc, OperationException):
             response = exc.response
-            assert response.code == OperationResponse.NO_USER_INCORRECT_PASSWORD, "Response code is not INCORRECT CREDENTIALS after incorrect credentials call for login"
-            assert response.body is None, "Response body is not null after incorrect credentials call of login"
+            assert (
+                response.code == OperationResponse.NO_USER_INCORRECT_PASSWORD
+            ), "Response code is not INCORRECT CREDENTIALS after incorrect credentials call for login"
+            assert (
+                response.body is None
+            ), "Response body is not null after incorrect credentials call of login"
         else:
-            raise AssertionError("Response is null after incorrect credentials call of login")
+            raise AssertionError(
+                "Response is null after incorrect credentials call of login"
+            )
 
     def test_call_login_already_logged_remote(self):
-        #arrange
+        # arrange
         correct_login = "user"
         incorrect_password = "somePassword"
         encodedIncorrect = "mocked_encoded"
         correct_session = 1
 
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.ALREADY_LOGGED, correct_session)
-
-        #arrange_2
-        account_manager = AccountManager(self.auth_source, self.data_source)
-
-        #act
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.ALREADY_LOGGED, correct_session
+        )
+
+        # arrange_2
+        account_manager = AccountManager(self.auth_source, self.data_source)
+
+        # act
         account = account_manager.login(correct_login, incorrect_password)
         exceptions = account_manager.get_exceptions()
         exc = exceptions[0] if exceptions else None
 
         # Asserts
-        assert account is None, "Account не должен быть создан при уже существующей авторизации"
+        assert (
+            account is None
+        ), "Account не должен быть создан при уже существующей авторизации"
         assert len(exceptions) == 1, "Количество ошибок должно быть ровно 1"
-        assert isinstance(exc, OperationException), "Исключение должно быть типа OperationException"
-        assert exc.response.body == correct_session, f"Session_id в ответе отличается от {correct_session}"
-        assert exc.response.code == OperationResponse.ALREADY_LOGGED, "Неверный код ошибки ALREADY_LOGGED"
+        assert isinstance(
+            exc, OperationException
+        ), "Исключение должно быть типа OperationException"
+        assert (
+            exc.response.body == correct_session
+        ), f"Session_id в ответе отличается от {correct_session}"
+        assert (
+            exc.response.code == OperationResponse.ALREADY_LOGGED
+        ), "Неверный код ошибки ALREADY_LOGGED"
 
     def test_call_login_already_logged_local(self):
-        #arrange
+        # arrange
         correct_login = "user"
         incorrect_password = "somePassword"
         encodedIncorrect = "mocked_encoded"
         correct_session = 1
 
-        #record
+        # record
         self.auth_source.login.side_effect = [
             OperationResponse(OperationResponse.SUCCEED, correct_session),
-            OperationResponse(OperationResponse.ALREADY_LOGGED, correct_session)]
-
-        #arrange_2
+            OperationResponse(OperationResponse.ALREADY_LOGGED, correct_session),
+        ]
+
+        # arrange_2
         account_manager = AccountManager(self.auth_source, self.data_source)
         account_manager.login(correct_login, incorrect_password)
 
-        #act
+        # act
         account = account_manager.login(correct_login, incorrect_password)
         exceptions = account_manager.get_exceptions()
-        exc = exceptions[-1] if exceptions else None  # Последний exception после повторного вызова login
+        exc = (
+            exceptions[-1] if exceptions else None
+        )  # Последний exception после повторного вызова login
 
         # Asserts аналогичны предыдущему тесту с поправкой на локальный кеш:
-        assert account is None, "Account is not null after already logged state from local cache for login"
-        assert len(
-            exceptions) == 1, "AccountManager contains 0 or >1 errors after already logged state from local cache for login"
-        assert isinstance(exc,
-                          OperationException), "Response is null after already logged state from local cache for login"
-        assert exc.response.body == correct_session, "Response body is equal to already logged session after already logged state from local cache for login"
-        assert exc.response.code == OperationResponse.ALREADY_LOGGED, "Response code is not ALREADY LOGGED after already logged state from local cache for login"
-
-
-    #here
+        assert (
+            account is None
+        ), "Account is not null after already logged state from local cache for login"
+        assert (
+            len(exceptions) == 1
+        ), "AccountManager contains 0 or >1 errors after already logged state from local cache for login"
+        assert isinstance(
+            exc, OperationException
+        ), "Response is null after already logged state from local cache for login"
+        assert (
+            exc.response.body == correct_session
+        ), "Response body is equal to already logged session after already logged state from local cache for login"
+        assert (
+            exc.response.code == OperationResponse.ALREADY_LOGGED
+        ), "Response code is not ALREADY LOGGED after already logged state from local cache for login"
+
+    # here
     def test_logout_success(self):
         # arrange
         correct_login = "user"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         correct_session = 1
 
         # record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, correct_session)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, correct_session
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.SUCCEED, None
+        )
 
         # arrange_2
         account_manager = AccountManager(self.auth_source, self.data_source)
         account = account_manager.login(correct_login, correct_password)
 
         # act
         logout_result = account_manager.logout(account)
 
         # assert
-        assert logout_result is True, "False returned after succeed call of logout on correct state and credentials"
-        assert len(
-            account_manager.get_exceptions()) == 0, "Exceptions happens during succeed call of logout on correct state and credentials"
-
+        assert (
+            logout_result is True
+        ), "False returned after succeed call of logout on correct state and credentials"
+        assert (
+            len(account_manager.get_exceptions()) == 0
+        ), "Exceptions happens during succeed call of logout on correct state and credentials"
 
     def test_logout_not_logged_remote(self):
         # arrange
         correct_login = "user"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         correct_session = 1
 
         # record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, correct_session)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.NOT_LOGGED, None)
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, correct_session
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.NOT_LOGGED, None
+        )
 
         # arrange_2
         account_manager = AccountManager(self.auth_source, self.data_source)
         account = account_manager.login(correct_login, correct_password)
 
         # act
         logout_result = account_manager.logout(account)
         exc = account_manager.get_exceptions()[0]
 
         # assert
-        assert logout_result is False, "Logout result is true for not_logged code from remote server during logout"
-        assert len(
-            account_manager.get_exceptions()) == 1, "There are 0 or >1 exceptions for not_logged code from remote server during logout"
-        assert exc.response is not None, "Response is null for not_logged code from remote server during logout"
-        assert exc.response.body is None, "Response body is null for NOT LOGGED not_logged code from remote server during logout"
-        assert exc.response.code == OperationResponse.NOT_LOGGED, "Response code is not NOT LOGGED not_logged code from remote server during logout"
-
+        assert (
+            logout_result is False
+        ), "Logout result is true for not_logged code from remote server during logout"
+        assert (
+            len(account_manager.get_exceptions()) == 1
+        ), "There are 0 or >1 exceptions for not_logged code from remote server during logout"
+        assert (
+            exc.response is not None
+        ), "Response is null for not_logged code from remote server during logout"
+        assert (
+            exc.response.body is None
+        ), "Response body is null for NOT LOGGED not_logged code from remote server during logout"
+        assert (
+            exc.response.code == OperationResponse.NOT_LOGGED
+        ), "Response code is not NOT LOGGED not_logged code from remote server during logout"
 
     def test_logout_not_logged_local(self):
         # arrange
         correct_login = "user"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         correct_session = 1
 
         # record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, correct_session)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, correct_session
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.SUCCEED, None
+        )
 
         # arrange_2
         account_manager = AccountManager(self.auth_source, self.data_source)
         account = account_manager.login(correct_login, correct_password)
         account_manager.logout(account)  # First logout call
@@ -197,17 +259,25 @@
         # act
         logout_result = account_manager.logout(account)  # Second logout attempt
         exc = account_manager.get_exceptions()[0]
 
         # assert
-        assert logout_result is False, "Logout result is true for logout call with no account in cache"
-        assert len(
-            account_manager.get_exceptions()) == 1, "There are 0 or >1 exceptions for logout call with no account in cache"
-        assert exc.response is not None, "Response is null for logout call with no account in cache"
-        assert exc.response.body is None, "Response body is not null for logout call with no account in cache"
-        assert exc.response.code == OperationResponse.NOT_LOGGED, "Response code is not NOT LOGGED for logout call with no account in cache"
-
+        assert (
+            logout_result is False
+        ), "Logout result is true for logout call with no account in cache"
+        assert (
+            len(account_manager.get_exceptions()) == 1
+        ), "There are 0 or >1 exceptions for logout call with no account in cache"
+        assert (
+            exc.response is not None
+        ), "Response is null for logout call with no account in cache"
+        assert (
+            exc.response.body is None
+        ), "Response body is not null for logout call with no account in cache"
+        assert (
+            exc.response.code == OperationResponse.NOT_LOGGED
+        ), "Response code is not NOT LOGGED for logout call with no account in cache"
 
     def test_account_manager_init_null_argument_first(self):
         # arrange
         manager = None
         data_source = "some_data_source"  # Предполагаем, что dataSource передается как параметр в Java-версии
@@ -215,69 +285,91 @@
         # act
         with pytest.raises(OperationException) as excinfo:
             AccountManager(None, self.data_source)
 
         exc = excinfo.value
-        assert exc is not None, "Exception is null after account manager init with first null argument"
-        assert exc.response is not None, "Exception response is null after account manager init with first null argument"
-        assert exc.response.code == OperationResponse.NULL_ARGUMENT, \
-            "Exception response code is not NULL ARGUMENT after account manager init with first null argument"
-        assert exc.response.body is None, \
-            "Exception response body is not null after account manager init with first null argument"
-
+        assert (
+            exc is not None
+        ), "Exception is null after account manager init with first null argument"
+        assert (
+            exc.response is not None
+        ), "Exception response is null after account manager init with first null argument"
+        assert (
+            exc.response.code == OperationResponse.NULL_ARGUMENT
+        ), "Exception response code is not NULL ARGUMENT after account manager init with first null argument"
+        assert (
+            exc.response.body is None
+        ), "Exception response body is not null after account manager init with first null argument"
 
     def test_account_manager_init_null_argument_second(self):
         # arrange
         # act
         with pytest.raises(OperationException) as excinfo:
             AccountManager(self.auth_source, None)
 
         exc = excinfo.value
-        assert exc is not None, "Exception is null after account manager init with second null argument"
-        assert exc.response is not None, "Exception response is null after account manager init with second null argument"
-        assert exc.response.code == OperationResponse.NULL_ARGUMENT, \
-            "Exception response code is not NULL ARGUMENT after account manager init with second null argument"
-        assert exc.response.body is None, \
-            "Exception response body is not null after account manager init with second null argument"
-
+        assert (
+            exc is not None
+        ), "Exception is null after account manager init with second null argument"
+        assert (
+            exc.response is not None
+        ), "Exception response is null after account manager init with second null argument"
+        assert (
+            exc.response.code == OperationResponse.NULL_ARGUMENT
+        ), "Exception response code is not NULL ARGUMENT after account manager init with second null argument"
+        assert (
+            exc.response.body is None
+        ), "Exception response body is not null after account manager init with second null argument"
 
     def test_account_manager_init_null_argument_both(self):
         # arrange
         # act
         with pytest.raises(OperationException) as excinfo:
             AccountManager(None, None)
 
         exc = excinfo.value
-        assert exc is not None, "Exception is null after account manager init with both null arguments"
-        assert exc.response is not None, "Exception response is null after account manager init with both null arguments"
-        assert exc.response.code == OperationResponse.NULL_ARGUMENT, \
-            "Exception response code is not NULL ARGUMENT after account manager init with both null arguments"
-        assert exc.response.body is None, \
-            "Exception response body is not null after account manager init with both null arguments"
-
+        assert (
+            exc is not None
+        ), "Exception is null after account manager init with both null arguments"
+        assert (
+            exc.response is not None
+        ), "Exception response is null after account manager init with both null arguments"
+        assert (
+            exc.response.code == OperationResponse.NULL_ARGUMENT
+        ), "Exception response code is not NULL ARGUMENT after account manager init with both null arguments"
+        assert (
+            exc.response.body is None
+        ), "Exception response body is not null after account manager init with both null arguments"
 
     # Тесты для login с null аргументами
     def test_login_null_argument_first(self):
         # arrange
         account_manager = AccountManager(self.auth_source, self.data_source)
 
         # act
         account = account_manager.login(None, "password")
-        exceptions = account_manager.get_exceptions()  # Предполагаем метод get_exceptions() вместо Java-коллекции
+        exceptions = (
+            account_manager.get_exceptions()
+        )  # Предполагаем метод get_exceptions() вместо Java-коллекции
         exc = exceptions[0] if exceptions else None
 
         # Assert
-        assert account is None, "Account is not null after login call with first null argument"
-        assert len(exceptions) == 1, \
-            "There are 0 or >1 exceptions after login call with first null argument"
-        assert exc.response is not None, \
-            "Exception response is null after login call with first null argument"
-        assert exc.response.code == OperationResponse.NULL_ARGUMENT, \
-            "Exception response code is not NULL ARGUMENT after login call with first null argument"
-        assert exc.response.body is None, \
-            "Exception response body is not null after login call with first null argument"
-
+        assert (
+            account is None
+        ), "Account is not null after login call with first null argument"
+        assert (
+            len(exceptions) == 1
+        ), "There are 0 or >1 exceptions after login call with first null argument"
+        assert (
+            exc.response is not None
+        ), "Exception response is null after login call with first null argument"
+        assert (
+            exc.response.code == OperationResponse.NULL_ARGUMENT
+        ), "Exception response code is not NULL ARGUMENT after login call with first null argument"
+        assert (
+            exc.response.body is None
+        ), "Exception response body is not null after login call with first null argument"
 
     def test_login_null_argument_second(self):
         # arrange
         account_manager = AccountManager(self.auth_source, self.data_source)
 
@@ -285,16 +377,25 @@
         account = account_manager.login("user1", None)
         exceptions = account_manager.get_exceptions()
         exc = exceptions[0] if exceptions else None
 
         # assert
-        assert account is None, "Account is not null after login call with second null argument"
-        assert len(exceptions) == 1, "There are 0 or >1 exceptions after login call with second null argument"
-        assert exc.response is not None, "Exception response is null after login call with second null argument"
-        assert exc.response.code == OperationResponse.NULL_ARGUMENT, "Exception response code is not NULL ARGUMENT after login call with second null argument"
-        assert exc.response.body is None, "Exception response body is not null after login call with second null argument"
-
+        assert (
+            account is None
+        ), "Account is not null after login call with second null argument"
+        assert (
+            len(exceptions) == 1
+        ), "There are 0 or >1 exceptions after login call with second null argument"
+        assert (
+            exc.response is not None
+        ), "Exception response is null after login call with second null argument"
+        assert (
+            exc.response.code == OperationResponse.NULL_ARGUMENT
+        ), "Exception response code is not NULL ARGUMENT after login call with second null argument"
+        assert (
+            exc.response.body is None
+        ), "Exception response body is not null after login call with second null argument"
 
     def test_logout_null_account(self):
         # arrange
         account_manager = AccountManager(self.auth_source, self.data_source)
 
@@ -302,16 +403,25 @@
         logout_result = account_manager.logout(None)
         exceptions = account_manager.get_exceptions()
         exc = exceptions[0] if exceptions else None
 
         # assert
-        assert not logout_result, "Logout result is true after logout call with null argument"
-        assert len(exceptions) == 1, "There are 0 or >1 exceptions after logout call with null argument"
-        assert exc.response is not None, "Exception response is null after logout call with null argument"
-        assert exc.response.code == OperationResponse.NULL_ARGUMENT, "Exception response code is not NULL ARGUMENT after logout call with null argument"
-        assert exc.response.body is None, "Exception response body is not null after logout call with null argument"
-
+        assert (
+            not logout_result
+        ), "Logout result is true after logout call with null argument"
+        assert (
+            len(exceptions) == 1
+        ), "There are 0 or >1 exceptions after logout call with null argument"
+        assert (
+            exc.response is not None
+        ), "Exception response is null after logout call with null argument"
+        assert (
+            exc.response.code == OperationResponse.NULL_ARGUMENT
+        ), "Exception response code is not NULL ARGUMENT after logout call with null argument"
+        assert (
+            exc.response.body is None
+        ), "Exception response body is not null after logout call with null argument"
 
     def test_logout_incorrect_session(self):
         # arrange
         correct_login = "user"
         correct_password = "somePassword"
@@ -319,12 +429,16 @@
         correct_session = 1
         incorrect_session = 9
         delta_correct_deposit = 100.0
 
         # record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, correct_session)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.INCORRECT_SESSION, None)
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, correct_session
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.INCORRECT_SESSION, None
+        )
 
         # arrange_2
         account_manager = AccountManager(self.auth_source, self.data_source)
         account = account_manager.login(correct_login, correct_password)
         account.active_session = incorrect_session  # assuming activeSession is named as active_session in Python
@@ -333,10 +447,20 @@
         logout_result = account_manager.logout(account)
         exceptions = account_manager.get_exceptions()
         exc = exceptions[0] if exceptions else None
 
         # assert
-        assert not logout_result, "logout result is true for logout call with server answer INCORRECT SESSION"
-        assert len(exceptions) == 1, "There are 0 or >1 exceptions for logout call with server answer INCORRECT SESSION"
-        assert exc.response is not None, "Exception response is null for logout call with server answer INCORRECT SESSION"
-        assert exc.response.code == OperationResponse.INCORRECT_SESSION, "Exception response code is not INCORRECT SESSION for logout call with server answer INCORRECT SESSION"
-        assert exc.response.body is None, "Exception response body is not null for logout call with server answer INCORRECT SESSION"
+        assert (
+            not logout_result
+        ), "logout result is true for logout call with server answer INCORRECT SESSION"
+        assert (
+            len(exceptions) == 1
+        ), "There are 0 or >1 exceptions for logout call with server answer INCORRECT SESSION"
+        assert (
+            exc.response is not None
+        ), "Exception response is null for logout call with server answer INCORRECT SESSION"
+        assert (
+            exc.response.code == OperationResponse.INCORRECT_SESSION
+        ), "Exception response code is not INCORRECT SESSION for logout call with server answer INCORRECT SESSION"
+        assert (
+            exc.response.body is None
+        ), "Exception response body is not null for logout call with server answer INCORRECT SESSION"
would reformat HW6_prepared\tests\ru\hse\client\TestServerlessAccountManagerAuth.py
--- HW6_prepared\src\ru\hse\client\AccountManager.py	2026-12-11 19:41:36+00:00
+++ HW6_prepared\src\ru\hse\client\AccountManager.py	2026-12-11 23:01:15.836623+00:00
@@ -8,11 +8,13 @@
 from ru.hse.OperationException import OperationException
 from ru.hse.OperationResponse import OperationResponse
 
 
 class AccountManager:
-    def __init__(self, serv: IAuthorizationSource, server_accounts_data: IAccountDataSource):
+    def __init__(
+        self, serv: IAuthorizationSource, server_accounts_data: IAccountDataSource
+    ):
         self.server_auth_data: Optional[IAuthorizationSource] = None
         self.server_accounts_data: Optional[IAccountDataSource] = None
         self.exceptions_list: deque[OperationException] = deque()
         self.accounts_lock = Lock()
         self.exceptions_lock = Lock()
@@ -38,61 +40,87 @@
     def _record_error(self, response: OperationResponse, allowed: set[int]) -> None:
         if response.code not in allowed:
             response = OperationResponse(OperationResponse.INCORRECT_RESPONSE, response)
         self.register_exception(OperationException(response))
 
-    def _save_account(self, login: str, response: OperationResponse) -> Optional[Account]:
-        if response.code == OperationResponse.SUCCEED and isinstance(response.body, Account):
+    def _save_account(
+        self, login: str, response: OperationResponse
+    ) -> Optional[Account]:
+        if response.code == OperationResponse.SUCCEED and isinstance(
+            response.body, Account
+        ):
             self.active_accounts[login] = response.body
             return response.body
         return None
 
     def register(self, login: str, password: str) -> Optional[Account]:
         hashed = self.get_encoded_password(password)
         if not login or hashed is None:
-            self.register_exception(OperationException(OperationResponse(OperationResponse.NULL_ARGUMENT)))
+            self.register_exception(
+                OperationException(OperationResponse(OperationResponse.NULL_ARGUMENT))
+            )
             return None
         with self.accounts_lock:
             if login in self.active_accounts:
-                self.register_exception(OperationException(OperationResponse(OperationResponse.ALREADY_INITIATED)))
+                self.register_exception(
+                    OperationException(
+                        OperationResponse(OperationResponse.ALREADY_INITIATED)
+                    )
+                )
                 return None
             response = self.call_register(login, hashed)
             account = self._save_account(login, response)
             if account is not None:
                 return account
-            self._record_error(response, {
-                OperationResponse.CONNECTION_ERROR,
-                OperationResponse.UNDEFINED_ERROR,
-                OperationResponse.INCORRECT_RESPONSE,
-                OperationResponse.ALREADY_LOGGED,
-            })
+            self._record_error(
+                response,
+                {
+                    OperationResponse.CONNECTION_ERROR,
+                    OperationResponse.UNDEFINED_ERROR,
+                    OperationResponse.INCORRECT_RESPONSE,
+                    OperationResponse.ALREADY_LOGGED,
+                },
+            )
         return None
 
     def login(self, login: str, password: str) -> Optional[Account]:
         hashed = self.get_encoded_password(password)
         if not login or hashed is None:
-            self.register_exception(OperationException(OperationResponse(OperationResponse.NULL_ARGUMENT)))
+            self.register_exception(
+                OperationException(OperationResponse(OperationResponse.NULL_ARGUMENT))
+            )
             return None
         with self.accounts_lock:
             active = self.active_accounts.get(login)
             if active is not None:
-                self.register_exception(OperationException(OperationResponse(OperationResponse.ALREADY_LOGGED, active.active_session)))
+                self.register_exception(
+                    OperationException(
+                        OperationResponse(
+                            OperationResponse.ALREADY_LOGGED, active.active_session
+                        )
+                    )
+                )
                 return None
             response = self.call_login(login, hashed)
             account = self._save_account(login, response)
             if account is not None:
                 return account
-            self._record_error(response, {
-                OperationResponse.CONNECTION_ERROR,
-                OperationResponse.UNDEFINED_ERROR,
-                OperationResponse.NO_USER_INCORRECT_PASSWORD,
-                OperationResponse.INCORRECT_RESPONSE,
-                OperationResponse.ALREADY_LOGGED,
-            })
+            self._record_error(
+                response,
+                {
+                    OperationResponse.CONNECTION_ERROR,
+                    OperationResponse.UNDEFINED_ERROR,
+                    OperationResponse.NO_USER_INCORRECT_PASSWORD,
+                    OperationResponse.INCORRECT_RESPONSE,
+                    OperationResponse.ALREADY_LOGGED,
+                },
+            )
         return None
 
-    def _auth_result(self, login: str, response: OperationResponse, allowed: set[int]) -> OperationResponse:
+    def _auth_result(
+        self, login: str, response: OperationResponse, allowed: set[int]
+    ) -> OperationResponse:
         if response.code == OperationResponse.SUCCEED:
             session = response.body
             if isinstance(session, int):
                 account = Account(login)
                 account.active_session = session
@@ -107,24 +135,32 @@
             raise RuntimeError("Authorization source is not initialized")
         return self.server_auth_data
 
     def call_register(self, login: str, password: str) -> OperationResponse:
         response = self._auth_source().register(login, password)
-        return self._auth_result(login, response, {
-            OperationResponse.CONNECTION_ERROR,
-            OperationResponse.UNDEFINED_ERROR,
-            OperationResponse.ALREADY_INITIATED,
-        })
+        return self._auth_result(
+            login,
+            response,
+            {
+                OperationResponse.CONNECTION_ERROR,
+                OperationResponse.UNDEFINED_ERROR,
+                OperationResponse.ALREADY_INITIATED,
+            },
+        )
 
     def call_login(self, login: str, password: str) -> OperationResponse:
         response = self._auth_source().login(login, password)
-        return self._auth_result(login, response, {
-            OperationResponse.CONNECTION_ERROR,
-            OperationResponse.UNDEFINED_ERROR,
-            OperationResponse.NO_USER_INCORRECT_PASSWORD,
-            OperationResponse.ALREADY_LOGGED,
-        })
+        return self._auth_result(
+            login,
+            response,
+            {
+                OperationResponse.CONNECTION_ERROR,
+                OperationResponse.UNDEFINED_ERROR,
+                OperationResponse.NO_USER_INCORRECT_PASSWORD,
+                OperationResponse.ALREADY_LOGGED,
+            },
+        )
 
     def call_logout(self, account: Account) -> OperationResponse:
         session = account.get_active_session()
         if session is None:
             return OperationResponse(OperationResponse.NOT_LOGGED)
@@ -139,27 +175,34 @@
             return response
         return OperationResponse(OperationResponse.INCORRECT_RESPONSE, response)
 
     def logout(self, account: Account) -> bool:
         if not account or not account.get_login():
-            self.register_exception(OperationException(OperationResponse(OperationResponse.NULL_ARGUMENT)))
+            self.register_exception(
+                OperationException(OperationResponse(OperationResponse.NULL_ARGUMENT))
+            )
             return False
         active_account = self.active_accounts.get(account.get_login())
         if not active_account:
-            self.register_exception(OperationException(OperationResponse(OperationResponse.NOT_LOGGED)))
+            self.register_exception(
+                OperationException(OperationResponse(OperationResponse.NOT_LOGGED))
+            )
             return False
         response = self.call_logout(active_account)
         if response.code == OperationResponse.SUCCEED:
             del self.active_accounts[account.get_login()]
             return True
-        self._record_error(response, {
-            OperationResponse.CONNECTION_ERROR,
-            OperationResponse.UNDEFINED_ERROR,
-            OperationResponse.NOT_LOGGED,
-            OperationResponse.INCORRECT_SESSION,
-            OperationResponse.INCORRECT_RESPONSE,
-        })
+        self._record_error(
+            response,
+            {
+                OperationResponse.CONNECTION_ERROR,
+                OperationResponse.UNDEFINED_ERROR,
+                OperationResponse.NOT_LOGGED,
+                OperationResponse.INCORRECT_SESSION,
+                OperationResponse.INCORRECT_RESPONSE,
+            },
+        )
         return False
 
     def register_exception(self, exception: OperationException) -> None:
         with self.exceptions_lock:
             self.exceptions_list.append(exception)
would reformat HW6_prepared\src\ru\hse\client\AccountManager.py
--- HW6_prepared\tests\ru\hse\client\TestServerlessAccountModuleData.py	2026-09-23 11:04:36+00:00
+++ HW6_prepared\tests\ru\hse\client\TestServerlessAccountModuleData.py	2026-12-11 23:01:16.260569+00:00
@@ -11,262 +11,331 @@
 class TestServerlessAccountModuleData:
     def setup_method(self):
         self.data_source = mock.create_autospec(IAccountDataSource)
 
     def test_deposit_no_source(self):
-        #arrange
+        # arrange
         correct_login = "user"
         correct_session = 1
         delta_correct = 100.0
         account = Account(correct_login)
         account.active_session = correct_session
 
-        #act
+        # act
         response = account.deposit(delta_correct)
 
-        #assert
-        assert response is not None, "Deposit function return is null for connection error"
-        assert response.code == OperationResponse.CONNECTION_ERROR, "Error code incorrect during deposit"
+        # assert
+        assert (
+            response is not None
+        ), "Deposit function return is null for connection error"
+        assert (
+            response.code == OperationResponse.CONNECTION_ERROR
+        ), "Error code incorrect during deposit"
         assert response.body is None, "Body should be null for connection error"
 
     def test_deposit_success(self):
-        #arrange
+        # arrange
         correct_login = "user"
         correct_session = 1
         delta_correct = 100.0
 
-        #record
-        self.data_source.deposit.return_value = OperationResponse(OperationResponse.SUCCEED, delta_correct)
-
-        #arrange_2
-        account = Account(correct_login)
-        account.init_data_storage(self.data_source)  # Метод инициализации dataSource, возможно другой название
-        account.active_session = correct_session
-
-        #act
+        # record
+        self.data_source.deposit.return_value = OperationResponse(
+            OperationResponse.SUCCEED, delta_correct
+        )
+
+        # arrange_2
+        account = Account(correct_login)
+        account.init_data_storage(
+            self.data_source
+        )  # Метод инициализации dataSource, возможно другой название
+        account.active_session = correct_session
+
+        # act
         response = account.deposit(delta_correct)
 
-        #assert
+        # assert
         assert response is not None, "Response is null for correct deposit"
-        assert response.code == OperationResponse.SUCCEED, "Response code is not succeed for correct deposit"
-        assert response.body is not None, "Response data field is null for correct deposit"
-        assert isinstance(response.body, float), "Response data field value has incorrect type for correct deposit"
-        assert math.isclose(response.body, delta_correct,
-                            rel_tol=1e-3), "Returned balance after correct deposit is not equal to value added by deposit"
+        assert (
+            response.code == OperationResponse.SUCCEED
+        ), "Response code is not succeed for correct deposit"
+        assert (
+            response.body is not None
+        ), "Response data field is null for correct deposit"
+        assert isinstance(
+            response.body, float
+        ), "Response data field value has incorrect type for correct deposit"
+        assert math.isclose(
+            response.body, delta_correct, rel_tol=1e-3
+        ), "Returned balance after correct deposit is not equal to value added by deposit"
 
     # Для параметраризованных тестов:
-    @pytest.mark.parametrize("exception_code", [
-        OperationResponse.NOT_LOGGED,
-        OperationResponse.CONNECTION_ERROR,
-        OperationResponse.UNDEFINED_ERROR,
-    ])
+    @pytest.mark.parametrize(
+        "exception_code",
+        [
+            OperationResponse.NOT_LOGGED,
+            OperationResponse.CONNECTION_ERROR,
+            OperationResponse.UNDEFINED_ERROR,
+        ],
+    )
     def test_deposit_exceptions(self, exception_code):
-        #arrange
+        # arrange
         correct_login = "user"
         correct_session = 1
         delta_correct = 100.0
 
-        #record
+        # record
         self.data_source.deposit.return_value = OperationResponse(exception_code, None)
 
-        #arrange_2
-        account = Account(correct_login)
-        account.init_data_storage(self.data_source)
-        account.active_session = correct_session
-
-        #act
+        # arrange_2
+        account = Account(correct_login)
+        account.init_data_storage(self.data_source)
+        account.active_session = correct_session
+
+        # act
         response = account.deposit(delta_correct)
 
-        #assert
+        # assert
         code_message = OperationResponse.code_to_error_message(exception_code)
-        assert response is not None, f"Response is null on deposit with system code({code_message})"
-        assert response.code == exception_code, f"Response return value is not expected system code for incorrect deposit ({code_message})"
-        assert response.body is None, f"Reponse data field is not null for server code where it needs to be so({code_message})"
+        assert (
+            response is not None
+        ), f"Response is null on deposit with system code({code_message})"
+        assert (
+            response.code == exception_code
+        ), f"Response return value is not expected system code for incorrect deposit ({code_message})"
+        assert (
+            response.body is None
+        ), f"Reponse data field is not null for server code where it needs to be so({code_message})"
 
     def test_withdraw_no_source(self):
-        #arrange
+        # arrange
         correct_login = "user"
         correct_session = 1
         delta_withdraw = 100.0
         account = Account(correct_login)
         account.active_session = correct_session  # Здесь может быть ошибка, если session не инициализирована корректно
 
-        #act
+        # act
         response = account.withdraw(delta_withdraw)
 
-        #assert
-        assert response is not None, "Response is not null for withdraw on not connected account"
-        assert response.code == OperationResponse.CONNECTION_ERROR, "Response code is not connection error for not connected account and withdraw call"
-        assert response.body is None, "Response code is not null for withdraw on not connected account"
+        # assert
+        assert (
+            response is not None
+        ), "Response is not null for withdraw on not connected account"
+        assert (
+            response.code == OperationResponse.CONNECTION_ERROR
+        ), "Response code is not connection error for not connected account and withdraw call"
+        assert (
+            response.body is None
+        ), "Response code is not null for withdraw on not connected account"
 
     def test_withdraw_no_money(self):
-        #arrange
+        # arrange
         correct_login = "user"
         correct_session = 1
         init_balance = 50.0
         delta_too_much_withdraw = 100.0
 
-        #record
-        self.data_source.withdraw.return_value = OperationResponse(OperationResponse.NO_MONEY, init_balance)
-
-        #arrange_2
+        # record
+        self.data_source.withdraw.return_value = OperationResponse(
+            OperationResponse.NO_MONEY, init_balance
+        )
+
+        # arrange_2
         account = Account(correct_login)
         account.init_data_storage(self.data_source)
         account.active_session = correct_session
 
         # Act
         response = account.withdraw(delta_too_much_withdraw)
 
         # Assert
         assert response is not None, "Response is null for too-much call on withdraw"
-        assert response.code == OperationResponse.NO_MONEY, "Response code is not NO_MONEY for too-much withdraw call"
-        assert math.isclose(response.body, init_balance,
-                            rel_tol=1e-3), "Response data is not a start balance for NO_MONEY on too-much withdraw"
+        assert (
+            response.code == OperationResponse.NO_MONEY
+        ), "Response code is not NO_MONEY for too-much withdraw call"
+        assert math.isclose(
+            response.body, init_balance, rel_tol=1e-3
+        ), "Response data is not a start balance for NO_MONEY on too-much withdraw"
 
     def test_withdraw_success(self):
-        #arrange
+        # arrange
         correct_login = "user"
         correct_session = 1
         init_balance = 100.0
         delta_correct_deposit = 100.0
         delta_correct_withdraw = 100.0
 
-        #record
-        deposit_response = OperationResponse(OperationResponse.SUCCEED, delta_correct_deposit)
-        withdraw_response = OperationResponse(OperationResponse.SUCCEED, delta_correct_deposit - delta_correct_withdraw)
+        # record
+        deposit_response = OperationResponse(
+            OperationResponse.SUCCEED, delta_correct_deposit
+        )
+        withdraw_response = OperationResponse(
+            OperationResponse.SUCCEED, delta_correct_deposit - delta_correct_withdraw
+        )
         self.data_source.deposit.return_value = deposit_response
         self.data_source.withdraw.return_value = withdraw_response
 
-        #arrange_2
+        # arrange_2
         account = Account(correct_login)
         account.init_data_storage(self.data_source)
         account.active_session = correct_session
         account.deposit(delta_correct_deposit)
 
-        #act
+        # act
         response = account.withdraw(delta_correct_withdraw)
 
-        #assert
+        # assert
         assert response is not None, "Response is null for correct withdraw"
-        assert response.code == OperationResponse.SUCCEED, "Response code is not Succeed for correct withdraw"
-        assert response.body is not None, "Response data is null when it needs to be not-null for correct withdraw"
-        assert isinstance(response.body, float), "Response data type is not Double as expected for correct withdraw"
-        assert math.isclose(response.body, delta_correct_deposit - delta_correct_withdraw, rel_tol=1e-3), \
-            "Withdraw result is not equal to deposit-withdraw for correct withdraw"
-
-    @pytest.mark.parametrize("exception_code", [
-        OperationResponse.NOT_LOGGED,
-        OperationResponse.CONNECTION_ERROR,
-        OperationResponse.UNDEFINED_ERROR
-    ])
+        assert (
+            response.code == OperationResponse.SUCCEED
+        ), "Response code is not Succeed for correct withdraw"
+        assert (
+            response.body is not None
+        ), "Response data is null when it needs to be not-null for correct withdraw"
+        assert isinstance(
+            response.body, float
+        ), "Response data type is not Double as expected for correct withdraw"
+        assert math.isclose(
+            response.body, delta_correct_deposit - delta_correct_withdraw, rel_tol=1e-3
+        ), "Withdraw result is not equal to deposit-withdraw for correct withdraw"
+
+    @pytest.mark.parametrize(
+        "exception_code",
+        [
+            OperationResponse.NOT_LOGGED,
+            OperationResponse.CONNECTION_ERROR,
+            OperationResponse.UNDEFINED_ERROR,
+        ],
+    )
     def test_withdraw_exceptions(self, exception_code):
-        #arrange
+        # arrange
         correct_login = "user"
         correct_session = 1
         init_balance = 50.0
         delta_correct_withdraw = 100.0
 
-        #record
+        # record
         self.data_source.withdraw.return_value = OperationResponse(exception_code, None)
 
-        #arrange_2
-        account = Account(correct_login)
-        account.init_data_storage(self.data_source)
-        account.active_session = correct_session
-
-        #act
+        # arrange_2
+        account = Account(correct_login)
+        account.init_data_storage(self.data_source)
+        account.active_session = correct_session
+
+        # act
         response = account.withdraw(delta_correct_withdraw)
 
-        #assert
-        assert response is not None, (
-            f"Response is null for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
-        )
-        assert response.code == exception_code, (
-            f"Response code is not equal to server code for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
-        )
-        assert response.body is None, (
-            f"Withdraw result body not null for server code {OperationResponse.code_to_error_message(exception_code)}"
-        )
+        # assert
+        assert (
+            response is not None
+        ), f"Response is null for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
+        assert (
+            response.code == exception_code
+        ), f"Response code is not equal to server code for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
+        assert (
+            response.body is None
+        ), f"Withdraw result body not null for server code {OperationResponse.code_to_error_message(exception_code)}"
 
     def test_get_balance_no_source(self):
-        #arrange
-        correct_login = "user"
-        correct_session = 1
-        account = Account(correct_login)
-        account.active_session = correct_session
-
-        #act
+        # arrange
+        correct_login = "user"
+        correct_session = 1
+        account = Account(correct_login)
+        account.active_session = correct_session
+
+        # act
         response = account.get_balance()
 
-        #assert
-        assert response is not None, (
-            "Response is null for getBalance on not connected account"
-        )
-        assert response.code == OperationResponse.CONNECTION_ERROR, (
-            f"Expected CONNECTION_ERROR but got Connection error in getBalance test"
-        )
-        assert response.body is None, (
-            "Response data body should be None when no dataSource initialized"
-        )
+        # assert
+        assert (
+            response is not None
+        ), "Response is null for getBalance on not connected account"
+        assert (
+            response.code == OperationResponse.CONNECTION_ERROR
+        ), f"Expected CONNECTION_ERROR but got Connection error in getBalance test"
+        assert (
+            response.body is None
+        ), "Response data body should be None when no dataSource initialized"
 
     def test_get_balance_success(self):
-        #arrange
+        # arrange
         correct_login = "user"
         correct_session = 1
         init_balance = 50.0
 
-        #record
-        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, init_balance)
-
-        #arrange_2
-        account = Account(correct_login)
-        account.init_data_storage(self.data_source)
-        account.active_session = correct_session
-
-        #act
+        # record
+        self.data_source.get_balance.return_value = OperationResponse(
+            OperationResponse.SUCCEED, init_balance
+        )
+
+        # arrange_2
+        account = Account(correct_login)
+        account.init_data_storage(self.data_source)
+        account.active_session = correct_session
+
+        # act
         response = account.get_balance()
 
         assert response is not None, "Response is null for correct getBalance"
-        assert response.code == OperationResponse.SUCCEED, "Response code is not succeed for correct getBalance"
-        assert response.body is not None, "Response data is null where it needs to be not null for correct getBalance"
-        assert isinstance(response.body, float), "Response data have incorrect type for correct getBalance"
-        assert math.isclose(response.body, init_balance,
-                            rel_tol=1e-3), "Response data is not equal to balance according to correct getBalance"
+        assert (
+            response.code == OperationResponse.SUCCEED
+        ), "Response code is not succeed for correct getBalance"
+        assert (
+            response.body is not None
+        ), "Response data is null where it needs to be not null for correct getBalance"
+        assert isinstance(
+            response.body, float
+        ), "Response data have incorrect type for correct getBalance"
+        assert math.isclose(
+            response.body, init_balance, rel_tol=1e-3
+        ), "Response data is not equal to balance according to correct getBalance"
 
     # Параметризованный тест для проверки исключений
-    @pytest.mark.parametrize("exception_code", [
-        OperationResponse.NOT_LOGGED,
-        OperationResponse.CONNECTION_ERROR,
-        OperationResponse.UNDEFINED_ERROR
-    ])
+    @pytest.mark.parametrize(
+        "exception_code",
+        [
+            OperationResponse.NOT_LOGGED,
+            OperationResponse.CONNECTION_ERROR,
+            OperationResponse.UNDEFINED_ERROR,
+        ],
+    )
     def test_get_balance_exceptions(self, exception_code):
-        #arrange
+        # arrange
         correct_login = "user"
         correct_session = 1
         init_balance = 50.0
 
-        #record
+        # record
         error_response = OperationResponse(exception_code, None)
         self.data_source.get_balance.return_value = error_response
 
-        #arrange_2
-        account = Account(correct_login)
-        account.init_data_storage(self.data_source)
-        account.active_session = correct_session
-
-        #act
+        # arrange_2
+        account = Account(correct_login)
+        account.init_data_storage(self.data_source)
+        account.active_session = correct_session
+
+        # act
         response = account.get_balance()
 
-        #assert
-        assert response is not None, f"Response is null for getBalance with server code {OperationResponse.code_to_error_message(exception_code)}"
-        assert response.code == exception_code, f"Response code is not equal to server code for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
-        assert response.body is None, f"Response data is not null for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
+        # assert
+        assert (
+            response is not None
+        ), f"Response is null for getBalance with server code {OperationResponse.code_to_error_message(exception_code)}"
+        assert (
+            response.code == exception_code
+        ), f"Response code is not equal to server code for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
+        assert (
+            response.body is None
+        ), f"Response data is not null for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
 
     def test_account_get_login(self):
-        #arrange
-        correct_login = "user"
-
-        #act
-        account = Account(correct_login)
-
-        #assert
-        assert correct_login == account.get_login(), "account login is not equal to passed throw constructor"
+        # arrange
+        correct_login = "user"
+
+        # act
+        account = Account(correct_login)
+
+        # assert
+        assert (
+            correct_login == account.get_login()
+        ), "account login is not equal to passed throw constructor"
would reformat HW6_prepared\tests\ru\hse\client\TestServerlessAccountModuleData.py
--- HW6_prepared\tests\ru\hse\client\TestServerlessClientIntegrationAuth.py	2026-09-23 11:04:36+00:00
+++ HW6_prepared\tests\ru\hse\client\TestServerlessClientIntegrationAuth.py	2026-12-11 23:01:16.340569+00:00
@@ -1,6 +1,5 @@
-
 import pytest
 from unittest import mock
 
 from ru.hse.OperationException import OperationException
 from ru.hse.Account import Account
@@ -8,136 +7,172 @@
 from ru.hse.client.AccountManager import AccountManager
 from ru.hse.client.Client import Client
 from ru.hse.IAuthorizationSource import IAuthorizationSource
 from ru.hse.IAccountDataSource import IAccountDataSource
 
+
 class TestServerlessClientIntegrationAuth:
     def setup_method(self):
         self.data_source = mock.create_autospec(IAccountDataSource)
         self.auth_source = mock.create_autospec(IAuthorizationSource)
 
-
     def test_client_login_correct_success(self):
-        #arrange
-        correct_login = "someLogin"
-        correct_password = "somePassword"
-        encoded_password = AccountManager.get_encoded_password(correct_password)
-        session_id = 1
-
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-
-        #arrange_2
-        client = Client(self.auth_source, self.data_source)
-
-        #act
+        # arrange
+        correct_login = "someLogin"
+        correct_password = "somePassword"
+        encoded_password = AccountManager.get_encoded_password(correct_password)
+        session_id = 1
+
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+
+        # arrange_2
+        client = Client(self.auth_source, self.data_source)
+
+        # act
         account = client.login(correct_login, correct_password)
 
-        #assert
+        # assert
         assert account is not None, "Account is null after succeed login"
-        assert account.active_session == session_id, "Active session incorrect after correct login"
-
-    @pytest.mark.parametrize("exception_code", [
-        OperationResponse.CONNECTION_ERROR,
-        OperationResponse.NO_USER_INCORRECT_PASSWORD,
-        OperationResponse.ALREADY_LOGGED
-    ])
+        assert (
+            account.active_session == session_id
+        ), "Active session incorrect after correct login"
+
+    @pytest.mark.parametrize(
+        "exception_code",
+        [
+            OperationResponse.CONNECTION_ERROR,
+            OperationResponse.NO_USER_INCORRECT_PASSWORD,
+            OperationResponse.ALREADY_LOGGED,
+        ],
+    )
     def test_client_login_exceptions(self, exception_code):
-        #arrange
-        correct_login = "someLogin"
-        correct_password = "somePassword"
-        encoded_password = AccountManager.get_encoded_password(correct_password)
-        session_id = 1
-
-        #record
-        self.auth_source.login.return_value = OperationResponse(exception_code, session_id)
-
-        #arrange_2
-        client = Client(self.auth_source, self.data_source)
-
-        #act
+        # arrange
+        correct_login = "someLogin"
+        correct_password = "somePassword"
+        encoded_password = AccountManager.get_encoded_password(correct_password)
+        session_id = 1
+
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            exception_code, session_id
+        )
+
+        # arrange_2
+        client = Client(self.auth_source, self.data_source)
+
+        # act
         with pytest.raises(OperationException) as excinfo:
-            client.login(correct_login, correct_password)#, f"Exception not thrown after some server code({OperationResponse.code_to_error_message(exception_code)})"
-
-        #assert
-        assert excinfo.value.response.code == exception_code, "Exception code is not relevant to server answer"
+            client.login(
+                correct_login, correct_password
+            )  # , f"Exception not thrown after some server code({OperationResponse.code_to_error_message(exception_code)})"
+
+        # assert
+        assert (
+            excinfo.value.response.code == exception_code
+        ), "Exception code is not relevant to server answer"
 
     def test_client_logout_login_correct_success(self):
-        #arrange
-        correct_login = "someLogin"
-        correct_password = "somePassword"
-        encoded_password = AccountManager.get_encoded_password(correct_password)
-        session_id = 1
-
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-
-
-        #arrange_2
+        # arrange
+        correct_login = "someLogin"
+        correct_password = "somePassword"
+        encoded_password = AccountManager.get_encoded_password(correct_password)
+        session_id = 1
+
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.SUCCEED, None
+        )
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+
+        # arrange_2
         client = Client(self.auth_source, self.data_source)
         a = client.login(correct_login, correct_password)
         client.logout(a)
 
-        #act
-        a = client.login(correct_login, correct_password)
-
-        #assert
-        assert a is not None, "Login - logout - login sequence needs to be succeed but it is not"
+        # act
+        a = client.login(correct_login, correct_password)
+
+        # assert
+        assert (
+            a is not None
+        ), "Login - logout - login sequence needs to be succeed but it is not"
 
     def test_client_login_login_already_logged(self):
-        #arrange
-        correct_login = "someLogin"
-        correct_password = "somePassword"
-        encoded_password = AccountManager.get_encoded_password(correct_password)
-        session_id = 1
-
-        #record
+        # arrange
+        correct_login = "someLogin"
+        correct_password = "somePassword"
+        encoded_password = AccountManager.get_encoded_password(correct_password)
+        session_id = 1
+
+        # record
         self.auth_source.login.side_effect = [
             OperationResponse(OperationResponse.SUCCEED, session_id),
-            OperationResponse(OperationResponse.ALREADY_LOGGED, None)
+            OperationResponse(OperationResponse.ALREADY_LOGGED, None),
         ]
 
-        #arrange_2
+        # arrange_2
         client = Client(self.auth_source, self.data_source)
         client.login(correct_login, correct_password)
 
-        #act
+        # act
         with pytest.raises(OperationException) as excinfo:
-            client.login(correct_login, correct_password), "Exception not thrown for login after some server code(" + OperationResponse.code_to_error_message(OperationResponse.ALREADY_LOGGED) + ")"
-
-        #assert
+            client.login(
+                correct_login, correct_password
+            ), "Exception not thrown for login after some server code(" + OperationResponse.code_to_error_message(
+                OperationResponse.ALREADY_LOGGED
+            ) + ")"
+
+        # assert
         exc = excinfo.value
-        assert exc.response.code == OperationResponse.ALREADY_LOGGED, "Logout failed after succeed local login"
+        assert (
+            exc.response.code == OperationResponse.ALREADY_LOGGED
+        ), "Logout failed after succeed local login"
 
     # clientLogoutNotLoggedRemote
     def test_client_logout_not_logged_remote(self):
-        #arrange
-        correct_login = "someLogin"
-        correct_password = "somePassword"
-        encoded_password = AccountManager.get_encoded_password(correct_password)
-        session_id = 1
-
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.NOT_LOGGED, None)
-
-        #arrange_2
-        client = Client(self.auth_source, self.data_source)
-        a = client.login(correct_login, correct_password)
-
-        #act
+        # arrange
+        correct_login = "someLogin"
+        correct_password = "somePassword"
+        encoded_password = AccountManager.get_encoded_password(correct_password)
+        session_id = 1
+
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.NOT_LOGGED, None
+        )
+
+        # arrange_2
+        client = Client(self.auth_source, self.data_source)
+        a = client.login(correct_login, correct_password)
+
+        # act
         with pytest.raises(OperationException) as excinfo:
             client.logout(a)
 
         exc = excinfo.value
 
-        #assert
-        assert exc is not None, "server returned not logged logout is not resulted by non-empty exeption"
-        assert exc.response is not None, "server returned not logged logout causes null response"
-        assert exc.response.code == OperationResponse.NOT_LOGGED, "server returned not logged logout causes non NOT LOGGER return code"
+        # assert
+        assert (
+            exc is not None
+        ), "server returned not logged logout is not resulted by non-empty exeption"
+        assert (
+            exc.response is not None
+        ), "server returned not logged logout causes null response"
+        assert (
+            exc.response.code == OperationResponse.NOT_LOGGED
+        ), "server returned not logged logout causes non NOT LOGGER return code"
 
     def test_client_logout_not_logged_local(self):
         # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
@@ -152,87 +187,114 @@
         with pytest.raises(OperationException) as exc_info:
             client.logout(a)
 
         # assert
         exc = exc_info.value
-        assert exc is not None, "not logged logout is not resulted by non-empty exeption"
+        assert (
+            exc is not None
+        ), "not logged logout is not resulted by non-empty exeption"
         assert exc.response is not None, "not logged logout causes null response"
-        assert exc.response.code == OperationResponse.NOT_LOGGED, "not logged logout causes non NOT LOGGER return code"
+        assert (
+            exc.response.code == OperationResponse.NOT_LOGGED
+        ), "not logged logout causes non NOT LOGGER return code"
 
     def test_client_logout_logged_success(self):
         # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         session_id = 1
 
         # record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
-
-        #arrange_2
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.SUCCEED, None
+        )
+
+        # arrange_2
         client = Client(self.auth_source, self.data_source)
         a = client.login(correct_login, correct_password)
 
         # act
         result = client.logout(a)
 
         # assert
         assert result is True, "Logout not succeed but it tends to be so"
 
-    @pytest.mark.parametrize("exception_code", [
-        OperationResponse.CONNECTION_ERROR,
-        OperationResponse.UNDEFINED_ERROR,
-    ])
+    @pytest.mark.parametrize(
+        "exception_code",
+        [
+            OperationResponse.CONNECTION_ERROR,
+            OperationResponse.UNDEFINED_ERROR,
+        ],
+    )
     def test_client_logout_exceptions(self, exception_code):
         # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         session_id = 1
 
         # record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
         self.auth_source.logout.return_value = OperationResponse(exception_code, None)
 
-        #arrange_2
+        # arrange_2
         client = Client(self.auth_source, self.data_source)
         a = client.login(correct_login, correct_password)
 
         # act
         with pytest.raises(OperationException) as exc_info:
-            client.logout(a), f"Exception not thrown for logout after some server code({OperationResponse.code_to_error_message(exception_code)})"
+            client.logout(
+                a
+            ), f"Exception not thrown for logout after some server code({OperationResponse.code_to_error_message(exception_code)})"
 
         # assert
         exc = exc_info.value
-        assert exc.response is not None, "Exception responce object is null after incorrect login"
-        assert exc.response.code == exception_code, "Exception code is not relevant to server answer"
+        assert (
+            exc.response is not None
+        ), "Exception responce object is null after incorrect login"
+        assert (
+            exc.response.code == exception_code
+        ), "Exception code is not relevant to server answer"
 
     def test_client_double_logout_logged_success(self):
-        #arrange
-        correct_login = "someLogin"
-        correct_password = "somePassword"
-        encoded_password = AccountManager.get_encoded_password(correct_password)  # Предположим, что метод get_encoded_password имитирован или существует в классе (используется как есть)
-        session_id = 1
-
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
+        # arrange
+        correct_login = "someLogin"
+        correct_password = "somePassword"
+        encoded_password = AccountManager.get_encoded_password(
+            correct_password
+        )  # Предположим, что метод get_encoded_password имитирован или существует в классе (используется как есть)
+        session_id = 1
+
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
         self.auth_source.logout.side_effect = [
             OperationResponse(OperationResponse.SUCCEED, None),
-            OperationResponse(OperationResponse.NOT_LOGGED, None)
+            OperationResponse(OperationResponse.NOT_LOGGED, None),
         ]
 
-        #arrange_2
+        # arrange_2
         client = Client(self.auth_source, self.data_source)
         account = client.login(correct_login, correct_password)
         client.logout(account)
 
-        #act
+        # act
         with pytest.raises(OperationException) as exc_info:
             client.logout(account)
 
         exc = exc_info.value
 
-        #assert
-        assert exc is not None, "second attempt logout is not resulted by non-empty exeption"
+        # assert
+        assert (
+            exc is not None
+        ), "second attempt logout is not resulted by non-empty exeption"
         assert exc.response is not None, "second attempt logout causes null response"
-        assert exc.response.code == OperationResponse.NOT_LOGGED, "second attempt logout causes non NOT LOGGER return code"
\ No newline at end of file
+        assert (
+            exc.response.code == OperationResponse.NOT_LOGGED
+        ), "second attempt logout causes non NOT LOGGER return code"
would reformat HW6_prepared\tests\ru\hse\client\TestServerlessClientIntegrationAuth.py
--- HW6_prepared\src\ru\hse\IAccountDataSource.py	2026-09-23 11:04:34+00:00
+++ HW6_prepared\src\ru\hse\IAccountDataSource.py	2026-12-11 23:01:16.476569+00:00
@@ -12,6 +12,6 @@
     def deposit(self, login: str, session: int, balance: float) -> OperationResponse:
         pass
 
     @abstractmethod
     def get_balance(self, login: str, session: int) -> OperationResponse:
-        pass
\ No newline at end of file
+        pass
would reformat HW6_prepared\src\ru\hse\IAccountDataSource.py
--- HW6_prepared\src\ru\hse\client\Client.py	2026-09-23 11:04:34+00:00
+++ HW6_prepared\src\ru\hse\client\Client.py	2026-12-11 23:01:16.648088+00:00
@@ -24,11 +24,11 @@
             for oe in exs:
                 if oe.response.code in [
                     OperationResponse.NULL_ARGUMENT,
                     OperationResponse.ALREADY_INITIATED,
                     OperationResponse.UNDEFINED_ERROR,
-                    OperationResponse.CONNECTION_ERROR
+                    OperationResponse.CONNECTION_ERROR,
                 ]:
                     raise oe
                 else:
                     print(oe)
         return account
@@ -42,11 +42,11 @@
                 if oe.response.code in [
                     OperationResponse.NULL_ARGUMENT,
                     OperationResponse.UNDEFINED_ERROR,
                     OperationResponse.CONNECTION_ERROR,
                     OperationResponse.ALREADY_LOGGED,
-                    OperationResponse.NO_USER_INCORRECT_PASSWORD
+                    OperationResponse.NO_USER_INCORRECT_PASSWORD,
                 ]:
                     raise oe
                 else:
                     print(oe)
         return account
@@ -60,11 +60,11 @@
                 if oe.response.code in [
                     OperationResponse.UNDEFINED_ERROR,
                     OperationResponse.NULL_ARGUMENT,
                     OperationResponse.NOT_LOGGED,
                     OperationResponse.INCORRECT_SESSION,
-                    OperationResponse.CONNECTION_ERROR
+                    OperationResponse.CONNECTION_ERROR,
                 ]:
                     raise oe
                 else:
                     print(oe)
         return result
@@ -76,28 +76,28 @@
             return response.body
         if response.code == OperationResponse.INCORRECT_RESPONSE:
             print(response)
         else:
             raise OperationException(response)
-        return float('nan')
+        return float("nan")
 
     @staticmethod
     def withdraw(account, amount):
         response = account.withdraw(amount)
         if response.code == OperationResponse.SUCCEED:
             return response.body
         if response.code == OperationResponse.INCORRECT_RESPONSE:
             print(response)
         else:
             raise OperationException(response)
-        return float('nan')
+        return float("nan")
 
     @staticmethod
     def deposit(account, amount):
         response = account.deposit(amount)
         if response.code == OperationResponse.SUCCEED:
             return response.body
         if response.code == OperationResponse.INCORRECT_RESPONSE:
             print(response)
         else:
             raise OperationException(response)
-        return float('nan')
\ No newline at end of file
+        return float("nan")
would reformat HW6_prepared\src\ru\hse\client\Client.py
--- HW6_prepared\src\ru\hse\client\ApiClient.py	2026-12-11 19:41:36+00:00
+++ HW6_prepared\src\ru\hse\client\ApiClient.py	2026-12-11 23:01:16.718087+00:00
@@ -28,14 +28,18 @@
             return OperationResponse(OperationResponse.CONNECTION_ERROR, str(exc))
         except Exception as exc:
             return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(exc))
 
     def withdraw(self, login: str, session: int, balance: float) -> OperationResponse:
-        return self._post("/account/withdraw", {"login": login, "session": session, "amount": balance})
+        return self._post(
+            "/account/withdraw", {"login": login, "session": session, "amount": balance}
+        )
 
     def deposit(self, login: str, session: int, balance: float) -> OperationResponse:
-        return self._post("/account/deposit", {"login": login, "session": session, "amount": balance})
+        return self._post(
+            "/account/deposit", {"login": login, "session": session, "amount": balance}
+        )
 
     def get_balance(self, login: str, session: int) -> OperationResponse:
         return self._post("/account/balance", {"login": login, "session": session})
 
     def register(self, login: str, password: str) -> OperationResponse:
@@ -43,11 +47,13 @@
 
     def login(self, login: str, password: str) -> OperationResponse:
         return self._post("/login", {"login": login, "password": password})
 
     def logout(self, login: str, active_session: int) -> OperationResponse:
-        return self._post("/account/logout", {"login": login, "session": active_session})
+        return self._post(
+            "/account/logout", {"login": login, "session": active_session}
+        )
 
     def ping(self, host: str, retry_count: int) -> bool:
         if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9.:-]*", host):
             return False
         executable = shutil.which("ping")
would reformat HW6_prepared\src\ru\hse\client\ApiClient.py
--- HW6_prepared\tests\ru\hse\client\TestServerClientSystem.py	2026-12-11 19:43:48+00:00
+++ HW6_prepared\tests\ru\hse\client\TestServerClientSystem.py	2026-12-11 23:01:16.850119+00:00
@@ -42,11 +42,10 @@
             stdout=PIPE,
             stderr=PIPE,
             text=True,
         )
 
-
         try:
             _wait_port("127.0.0.1", 7000, timeout_s=12)
             yield "local-server"
         finally:
             self._stop_server(process)
@@ -75,35 +74,35 @@
 
     def setup_method(self):
         self.client = Client(os.getenv("SERVER_URL", "http://localhost:7000"), None)
 
     def test_client_register_success(self):
-        #arrange
+        # arrange
         rand_value = uuid4().hex[:16]
         login = f"loginRegisterCorrect_{rand_value}"
 
-        #act
+        # act
         account = self.client.register(login, "somePassword")
 
-        #assert
+        # assert
         assert account is not None
         assert isinstance(account.active_session, int)
         assert account.active_session >= 0
 
         self.client.logout(account)
 
     def test_client_login_success(self):
-        #arrange
+        # arrange
         rand_value = uuid4().hex[:16]
         login = f"loginCorrectForRelogin_{rand_value}"
         account = self.client.register(login, "somePassword")
         self.client.logout(account)
 
-        #act
+        # act
         account = self.client.login(login, "somePassword")
 
-        #assert
+        # assert
         assert account is not None
         assert isinstance(account.active_session, int)
         assert account.active_session >= 0
 
-        self.client.logout(account)
\ No newline at end of file
+        self.client.logout(account)
would reformat HW6_prepared\tests\ru\hse\client\TestServerClientSystem.py
--- HW6_prepared\tests\ru\hse\client\TestServerlessClientIntegrationData.py	2026-09-23 11:04:36+00:00
+++ HW6_prepared\tests\ru\hse\client\TestServerlessClientIntegrationData.py	2026-12-11 23:01:16.890120+00:00
@@ -1,6 +1,5 @@
-
 import pytest
 from unittest import mock
 
 from ru.hse.OperationException import OperationException
 from ru.hse.client.Client import Client
@@ -14,170 +13,227 @@
     def setup_method(self):
         self.data_source = mock.create_autospec(IAccountDataSource)
         self.auth_source = mock.create_autospec(IAuthorizationSource)
 
     def test_client_get_balance_correct_success(self):
-        #arrange
-        correct_login = "someLogin"
-        correct_password = "somePassword"
-        encoded_password = AccountManager.get_encoded_password(correct_password)
-        session_id = 1
-        start_balance = 0.0
-
-        #record (имитируем поведение)
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)
-
-        #arrange_2
-        client = Client(self.auth_source, self.data_source)
-        a = client.login(correct_login, correct_password)
-
-        #act
-        ret_balance = Client.get_balance(a)  # сохраняем оригинальное имя метода getBalance в camelCase как есть
-
-        #assert (сохраняем оригинальный текст)
+        # arrange
+        correct_login = "someLogin"
+        correct_password = "somePassword"
+        encoded_password = AccountManager.get_encoded_password(correct_password)
+        session_id = 1
+        start_balance = 0.0
+
+        # record (имитируем поведение)
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.data_source.get_balance.return_value = OperationResponse(
+            OperationResponse.SUCCEED, start_balance
+        )
+
+        # arrange_2
+        client = Client(self.auth_source, self.data_source)
+        a = client.login(correct_login, correct_password)
+
+        # act
+        ret_balance = Client.get_balance(
+            a
+        )  # сохраняем оригинальное имя метода getBalance в camelCase как есть
+
+        # assert (сохраняем оригинальный текст)
         assert start_balance == ret_balance, "Start balance not equal to expected one"
 
     def test_client_get_balance_local_not_logged_exceptions(self):
-        #arrange
-        correct_login = "someLogin"
-        correct_password = "somePassword"
-        encoded_password = AccountManager.get_encoded_password(correct_password)
-        session_id = 1
-        start_balance = 0.0
-
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
-        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.NOT_LOGGED, start_balance)
-
-        #arrange_2
+        # arrange
+        correct_login = "someLogin"
+        correct_password = "somePassword"
+        encoded_password = AccountManager.get_encoded_password(correct_password)
+        session_id = 1
+        start_balance = 0.0
+
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.SUCCEED, None
+        )
+        self.data_source.get_balance.return_value = OperationResponse(
+            OperationResponse.NOT_LOGGED, start_balance
+        )
+
+        # arrange_2
         client = Client(self.auth_source, self.data_source)
         a = client.login(correct_login, correct_password)
         client.logout(a)
 
-        #act & assert (сохраняем оригинальный текст с Java-шаблонами)
+        # act & assert (сохраняем оригинальный текст с Java-шаблонами)
         with pytest.raises(OperationException) as excinfo:
             Client.get_balance(
-                a), "Exception not thrown for getBalance after some server code(" + OperationResponse.code_to_error_message(
-                OperationResponse.NOT_LOGGED) + ")"
+                a
+            ), "Exception not thrown for getBalance after some server code(" + OperationResponse.code_to_error_message(
+                OperationResponse.NOT_LOGGED
+            ) + ")"
         exc = excinfo.value
 
-        #assert (сохраняем оригинальный текст)
-        assert exc.response is not None, "Exception responce is null during incorrect getBalance"
-        assert exc.response.code == OperationResponse.NOT_LOGGED, "Exception code is not relevant to server answer during incorrect getBalance"
-
-    @pytest.mark.parametrize("exception_code", [
-        OperationResponse.NOT_LOGGED,
-        OperationResponse.CONNECTION_ERROR,
-        OperationResponse.UNDEFINED_ERROR
-    ])
+        # assert (сохраняем оригинальный текст)
+        assert (
+            exc.response is not None
+        ), "Exception responce is null during incorrect getBalance"
+        assert (
+            exc.response.code == OperationResponse.NOT_LOGGED
+        ), "Exception code is not relevant to server answer during incorrect getBalance"
+
+    @pytest.mark.parametrize(
+        "exception_code",
+        [
+            OperationResponse.NOT_LOGGED,
+            OperationResponse.CONNECTION_ERROR,
+            OperationResponse.UNDEFINED_ERROR,
+        ],
+    )
     def test_client_get_balance_exceptions(self, exception_code):
-        #arrange
-        correct_login = "someLogin"
-        correct_password = "somePassword"
-        encoded_password = AccountManager.get_encoded_password(correct_password)
-        session_id = 1
-        start_balance = 0.0
-
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.data_source.get_balance.return_value = OperationResponse(exception_code, start_balance)
-
-        #arrange_2
-        client = Client(self.auth_source, self.data_source)
-        a = client.login(correct_login, correct_password)
-
-        #act & assert (сохраняем оригинальный текст с Java-шаблонами и параметризацию)
+        # arrange
+        correct_login = "someLogin"
+        correct_password = "somePassword"
+        encoded_password = AccountManager.get_encoded_password(correct_password)
+        session_id = 1
+        start_balance = 0.0
+
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.data_source.get_balance.return_value = OperationResponse(
+            exception_code, start_balance
+        )
+
+        # arrange_2
+        client = Client(self.auth_source, self.data_source)
+        a = client.login(correct_login, correct_password)
+
+        # act & assert (сохраняем оригинальный текст с Java-шаблонами и параметризацию)
         with pytest.raises(OperationException) as excinfo:
             Client.get_balance(
-                a), "Exception not thrown for getBalance after some server code(" + OperationResponse.code_to_error_message(
-                exception_code) + ")"
+                a
+            ), "Exception not thrown for getBalance after some server code(" + OperationResponse.code_to_error_message(
+                exception_code
+            ) + ")"
         exc = excinfo.value
 
-        #assert (сохраняем оригинальный текст)
+        # assert (сохраняем оригинальный текст)
         error_message = OperationResponse.code_to_error_message(
-            exception_code)  # сохраняем оригинальное имя метода codeToErrorMessage как есть
-        assert exc.response is not None, f"Exception responce is null during exceptio({error_message}) on getBalance"
-        assert exc.response.code == exception_code, f"Exception code is not relevant to server answer during exceptio({error_message}) on getBalance"
+            exception_code
+        )  # сохраняем оригинальное имя метода codeToErrorMessage как есть
+        assert (
+            exc.response is not None
+        ), f"Exception responce is null during exceptio({error_message}) on getBalance"
+        assert (
+            exc.response.code == exception_code
+        ), f"Exception code is not relevant to server answer during exceptio({error_message}) on getBalance"
 
     def test_client_deposit_correct_success(self):
-        #arrange
+        # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         session_id = 1
         delta_correct_deposit = 100.0
 
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.data_source.deposit.return_value = OperationResponse(OperationResponse.SUCCEED, delta_correct_deposit)
-
-        #arrange_2
-        client = Client(self.auth_source, self.data_source)
-        a = client.login(correct_login, correct_password)
-
-        #act
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.data_source.deposit.return_value = OperationResponse(
+            OperationResponse.SUCCEED, delta_correct_deposit
+        )
+
+        # arrange_2
+        client = Client(self.auth_source, self.data_source)
+        a = client.login(correct_login, correct_password)
+
+        # act
         ret_balance = client.deposit(a, delta_correct_deposit)
 
-        #assert
-        assert ret_balance == delta_correct_deposit, "returned balance after correct deposit not equal to expected one"
+        # assert
+        assert (
+            ret_balance == delta_correct_deposit
+        ), "returned balance after correct deposit not equal to expected one"
 
     def test_client_deposit_correct_get_balance_test_success(self):
-        #arrange
+        # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         session_id = 1
         delta_correct_deposit = 100.0
 
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.data_source.deposit.return_value = OperationResponse(OperationResponse.SUCCEED, delta_correct_deposit)
-        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, delta_correct_deposit)
-
-        #arrange_2
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.data_source.deposit.return_value = OperationResponse(
+            OperationResponse.SUCCEED, delta_correct_deposit
+        )
+        self.data_source.get_balance.return_value = OperationResponse(
+            OperationResponse.SUCCEED, delta_correct_deposit
+        )
+
+        # arrange_2
         client = Client(self.auth_source, self.data_source)
         a = client.login(correct_login, correct_password)
         client.deposit(a, delta_correct_deposit)  # act part of deposit
 
-        #act for get balance
+        # act for get balance
         ret_balance = client.get_balance(a)
 
-        #assert
-        assert ret_balance == delta_correct_deposit, "getBalance after correct deposit not equal to expected one"
+        # assert
+        assert (
+            ret_balance == delta_correct_deposit
+        ), "getBalance after correct deposit not equal to expected one"
 
     def test_client_deposit_local_not_logged_exception(self):
-        #arrange
+        # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         session_id = 1
         start_balance = 0.0
         delta_correct_deposit = 100.0
 
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
-        self.data_source.deposit.return_value = OperationResponse(OperationResponse.NOT_LOGGED, None)
-
-        #arrange_2
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.SUCCEED, None
+        )
+        self.data_source.deposit.return_value = OperationResponse(
+            OperationResponse.NOT_LOGGED, None
+        )
+
+        # arrange_2
         client = Client(self.auth_source, self.data_source)
         a = client.login(correct_login, correct_password)
         client.logout(a)  # perform logout
 
-        #act
+        # act
         with pytest.raises(OperationException) as excinfo:
-            client.deposit(a,
-                           delta_correct_deposit), "Exception not thrown for deposit after some server code(" + OperationResponse.code_to_error_message(
-                OperationResponse.NOT_LOGGED) + ")"
+            client.deposit(
+                a, delta_correct_deposit
+            ), "Exception not thrown for deposit after some server code(" + OperationResponse.code_to_error_message(
+                OperationResponse.NOT_LOGGED
+            ) + ")"
         exc = excinfo.value
 
-        #assert
-        assert exc.response is not None, "Exception responce is null for exception on incorrect deposit"
-        assert exc.response.code == OperationResponse.NOT_LOGGED, (
-            "Exception code is not relevant to server answer for exception on incorrect deposit")
+        # assert
+        assert (
+            exc.response is not None
+        ), "Exception responce is null for exception on incorrect deposit"
+        assert (
+            exc.response.code == OperationResponse.NOT_LOGGED
+        ), "Exception code is not relevant to server answer for exception on incorrect deposit"
 
     def test_client_deposit_not_logged_exception_get_balance(self):
         # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
@@ -185,15 +241,25 @@
         session_id = 1
         start_balance = 0.0
         delta_correct_deposit = 100.0
 
         # record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
-        self.data_source.deposit.return_value = OperationResponse(OperationResponse.NOT_LOGGED, None)
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.SUCCEED, None
+        )
+        self.data_source.deposit.return_value = OperationResponse(
+            OperationResponse.NOT_LOGGED, None
+        )
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.data_source.get_balance.return_value = OperationResponse(
+            OperationResponse.SUCCEED, start_balance
+        )
 
         # arrange_2
         client = Client(self.auth_source, self.data_source)
         a = client.login(correct_login, correct_password)
         client.logout(a)
@@ -207,47 +273,60 @@
 
         # act
         balance_after = Client.get_balance(a)
 
         # assert
-        assert start_balance == balance_after, "After not logged deposit balance was changed"
-
-    @pytest.mark.parametrize("exception_code", [
-        OperationResponse.NOT_LOGGED,
-        OperationResponse.CONNECTION_ERROR,
-        OperationResponse.UNDEFINED_ERROR,
-    ])
+        assert (
+            start_balance == balance_after
+        ), "After not logged deposit balance was changed"
+
+    @pytest.mark.parametrize(
+        "exception_code",
+        [
+            OperationResponse.NOT_LOGGED,
+            OperationResponse.CONNECTION_ERROR,
+            OperationResponse.UNDEFINED_ERROR,
+        ],
+    )
     def test_client_deposit_exceptions(self, exception_code):
         # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         session_id = 1
         delta_correct_deposit = 100.0
 
         # record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
         self.data_source.deposit.return_value = OperationResponse(exception_code, None)
 
         # arrange_2
         client = Client(self.auth_source, self.data_source)
         a = client.login(correct_login, correct_password)
 
         # act
         with pytest.raises(OperationException) as excinfo:
-            Client.deposit(a, delta_correct_deposit), \
-                f"Exception not thrown for deposit after some server code({OperationResponse.code_to_error_message(exception_code)})"
+            Client.deposit(
+                a, delta_correct_deposit
+            ), f"Exception not thrown for deposit after some server code({OperationResponse.code_to_error_message(exception_code)})"
 
         exc = excinfo.value
         # assert
-        assert exception_code == exc.response.code, "Exception code is not relevant to server answer"
-
-    @pytest.mark.parametrize("exception_code", [
-        OperationResponse.NOT_LOGGED,
-        OperationResponse.CONNECTION_ERROR,
-        OperationResponse.UNDEFINED_ERROR,
-    ])
+        assert (
+            exception_code == exc.response.code
+        ), "Exception code is not relevant to server answer"
+
+    @pytest.mark.parametrize(
+        "exception_code",
+        [
+            OperationResponse.NOT_LOGGED,
+            OperationResponse.CONNECTION_ERROR,
+            OperationResponse.UNDEFINED_ERROR,
+        ],
+    )
     def test_client_deposit_exceptions_get_balance(self, exception_code):
         # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
@@ -256,15 +335,19 @@
         delta_correct_deposit = 100.0
 
         # record
         self.auth_source.login.side_effect = [
             OperationResponse(OperationResponse.SUCCEED, session_id),
-            OperationResponse(OperationResponse.SUCCEED, session_id)
+            OperationResponse(OperationResponse.SUCCEED, session_id),
         ]
         self.data_source.deposit.return_value = OperationResponse(exception_code, None)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.data_source.get_balance.return_value = OperationResponse(
+            OperationResponse.SUCCEED, start_balance
+        )
 
         # arrange_2
         client = Client(self.auth_source, self.data_source)
         a = client.login(correct_login, correct_password)
         client.logout(a)
@@ -276,24 +359,29 @@
 
         # act
         balance_after_deposit = Client.get_balance(a)
 
         # assert
-        assert start_balance == balance_after_deposit, "After unsucceed not logged deposit balance was changed"
+        assert (
+            start_balance == balance_after_deposit
+        ), "After unsucceed not logged deposit balance was changed"
 
     def test_withdraw_no_money(self):
         # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         session_id = 1
         more_balance_withdraw = 100.0
         initial_balance = 50.0
 
         # record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.data_source.withdraw.return_value = OperationResponse(OperationResponse.NO_MONEY,
-                                                                     initial_balance)  # Предполагаем метод "withdrawal" вместо "withdraw"
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.data_source.withdraw.return_value = OperationResponse(
+            OperationResponse.NO_MONEY, initial_balance
+        )  # Предполагаем метод "withdrawal" вместо "withdraw"
 
         # arrange_2
         client = Client(self.auth_source, self.data_source)
         account = client.login(correct_login, correct_password)
 
@@ -301,171 +389,225 @@
         with pytest.raises(OperationException) as excinfo:
             Client.withdraw(account, more_balance_withdraw)
         exception = excinfo.value
 
         # assert
-        assert exception.response is not None, "Response is null for no-money call of withdraw"
-        assert exception.response.code == OperationResponse.NO_MONEY, "Return code is not NO MONEY for no-money call of withdraw"
-        assert exception.response.body == initial_balance, "Response body does not contain initial balance for no-money call of withdraw"
+        assert (
+            exception.response is not None
+        ), "Response is null for no-money call of withdraw"
+        assert (
+            exception.response.code == OperationResponse.NO_MONEY
+        ), "Return code is not NO MONEY for no-money call of withdraw"
+        assert (
+            exception.response.body == initial_balance
+        ), "Response body does not contain initial balance for no-money call of withdraw"
 
     def test_withdraw_successful(self):
         # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         session_id = 1
         deposit_amount = 500.0
         withdraw_amount = 200.0
 
         # record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.data_source.deposit.return_value = OperationResponse(OperationResponse.SUCCEED, deposit_amount)
-        self.data_source.withdraw.return_value = OperationResponse(OperationResponse.SUCCEED,
-                                                                   deposit_amount - withdraw_amount)
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.data_source.deposit.return_value = OperationResponse(
+            OperationResponse.SUCCEED, deposit_amount
+        )
+        self.data_source.withdraw.return_value = OperationResponse(
+            OperationResponse.SUCCEED, deposit_amount - withdraw_amount
+        )
 
         # arrange_2
         client = Client(self.auth_source, self.data_source)
         account = client.login(correct_login, correct_password)
         Client.deposit(account, deposit_amount)
 
         # act
         actual_balance = Client.withdraw(account, withdraw_amount)
 
         # assert
-        assert actual_balance == deposit_amount - withdraw_amount, "Incorrect balance after successful withdraw"
+        assert (
+            actual_balance == deposit_amount - withdraw_amount
+        ), "Incorrect balance after successful withdraw"
 
     def test_withdraw_correct_balance_success(self):
-        #arrange
+        # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(
-            correct_password)  # Замените на актуальную реализацию получения хеша пароля
+            correct_password
+        )  # Замените на актуальную реализацию получения хеша пароля
         session_id = 1
         start_balance = 0.0
         delta_withdraw = 100.0
         delta_deposit = 100.0
 
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.data_source.deposit.return_value = OperationResponse(OperationResponse.SUCCEED, delta_deposit)
-        self.data_source.withdraw.return_value = OperationResponse(OperationResponse.SUCCEED,
-                                                                   delta_deposit - delta_withdraw)
-        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED,
-                                                                     delta_deposit - delta_withdraw)
-
-        #arrange_2
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.data_source.deposit.return_value = OperationResponse(
+            OperationResponse.SUCCEED, delta_deposit
+        )
+        self.data_source.withdraw.return_value = OperationResponse(
+            OperationResponse.SUCCEED, delta_deposit - delta_withdraw
+        )
+        self.data_source.get_balance.return_value = OperationResponse(
+            OperationResponse.SUCCEED, delta_deposit - delta_withdraw
+        )
+
+        # arrange_2
         client = Client(self.auth_source, self.data_source)
         account = client.login(correct_login, correct_password)
         Client.deposit(account, delta_deposit)
         Client.withdraw(account, delta_withdraw)
 
-        #act
+        # act
         ret_balance = Client.get_balance(account)
 
-        #assert (сохранён оригинальный assert-текст)
+        # assert (сохранён оригинальный assert-текст)
         assert ret_balance == (
-                    delta_deposit - delta_withdraw), "getBalance after correct withdraw not equal to expected one"
+            delta_deposit - delta_withdraw
+        ), "getBalance after correct withdraw not equal to expected one"
 
     def test_withdraw_not_logged_exception(self):
-        #arrange
+        # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         session_id = 1
         delta_withdraw = 100.0
 
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
-        self.data_source.withdraw.return_value = OperationResponse(OperationResponse.NOT_LOGGED, None)
-
-        #arrange_2
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.SUCCEED, None
+        )
+        self.data_source.withdraw.return_value = OperationResponse(
+            OperationResponse.NOT_LOGGED, None
+        )
+
+        # arrange_2
         client = Client(self.auth_source, self.data_source)
         account = client.login(correct_login, correct_password)
         client.logout(account)
 
-        #act
+        # act
         with pytest.raises(OperationException) as excinfo:
-            Client.withdraw(account, delta_withdraw), \
-                f"Exception not thrown for withdraw after some server code({OperationResponse.code_to_error_message(OperationResponse.NOT_LOGGED)})"
+            Client.withdraw(
+                account, delta_withdraw
+            ), f"Exception not thrown for withdraw after some server code({OperationResponse.code_to_error_message(OperationResponse.NOT_LOGGED)})"
         exc = excinfo.value
 
-        #assert
-        assert exc.response is not None, "Exception responce is null after exception(\"+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+\") for withdraw"
-        assert exc.response.code == OperationResponse.NOT_LOGGED, \
-            "Exception code is not relevant to server answer after exception(\"+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+\") for withdraw"
+        # assert
+        assert (
+            exc.response is not None
+        ), 'Exception responce is null after exception("+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+") for withdraw'
+        assert (
+            exc.response.code == OperationResponse.NOT_LOGGED
+        ), 'Exception code is not relevant to server answer after exception("+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+") for withdraw'
 
     def test_withdraw_not_logged_get_balance(self):
-        #arrange
+        # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         session_id = 1
         start_balance = 0.0
         delta_withdraw = 100.0
 
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
-        self.data_source.withdraw.return_value = OperationResponse(OperationResponse.NOT_LOGGED, None)
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)
-
-        #arrange_2
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.SUCCEED, None
+        )
+        self.data_source.withdraw.return_value = OperationResponse(
+            OperationResponse.NOT_LOGGED, None
+        )
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.data_source.get_balance.return_value = OperationResponse(
+            OperationResponse.SUCCEED, start_balance
+        )
+
+        # arrange_2
         client = Client(self.auth_source, self.data_source)
         account = client.login(correct_login, correct_password)
         client.logout(account)
         try:
             Client.withdraw(account, delta_withdraw)
         except OperationException as _:
             pass
         new_account = client.login(correct_login, correct_password)
 
-        #act
+        # act
         balance_after = Client.get_balance(new_account)
 
-        #assert
-        assert balance_after == start_balance, "After not logged withdraw balance was changed"
-
-    @pytest.mark.parametrize("exception_code", [
-        OperationResponse.NOT_LOGGED,
-        OperationResponse.CONNECTION_ERROR,
-        OperationResponse.UNDEFINED_ERROR,
-    ])
+        # assert
+        assert (
+            balance_after == start_balance
+        ), "After not logged withdraw balance was changed"
+
+    @pytest.mark.parametrize(
+        "exception_code",
+        [
+            OperationResponse.NOT_LOGGED,
+            OperationResponse.CONNECTION_ERROR,
+            OperationResponse.UNDEFINED_ERROR,
+        ],
+    )
     def test_client_withdraw_exceptions(self, exception_code):
         # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         session_id = 1
         start_balance = 0.0
         delta_correct_withdraw = 100.0
 
         # record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
         self.data_source.withdraw.return_value = OperationResponse(exception_code, None)
 
         # arrange_2
         client = Client(self.auth_source, self.data_source)
         a = client.login(correct_login, correct_password)
 
         # act
         with pytest.raises(OperationException) as excinfo:
-            Client.withdraw(a, delta_correct_withdraw), \
-                f"Exception not thrown for deposit after some server code({OperationResponse.code_to_error_message(exception_code)})"
+            Client.withdraw(
+                a, delta_correct_withdraw
+            ), f"Exception not thrown for deposit after some server code({OperationResponse.code_to_error_message(exception_code)})"
         exc = excinfo.value
 
         # assert
-        assert exc.response is not None, \
-            f"Exception response is null for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
-        assert exc.response.code == exception_code, \
-            f"Exception code is not relevant to server answer for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
-
-    @pytest.mark.parametrize("exception_code", [
-        OperationResponse.NOT_LOGGED,
-        OperationResponse.CONNECTION_ERROR,
-        OperationResponse.UNDEFINED_ERROR
-    ])
+        assert (
+            exc.response is not None
+        ), f"Exception response is null for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
+        assert (
+            exc.response.code == exception_code
+        ), f"Exception code is not relevant to server answer for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
+
+    @pytest.mark.parametrize(
+        "exception_code",
+        [
+            OperationResponse.NOT_LOGGED,
+            OperationResponse.CONNECTION_ERROR,
+            OperationResponse.UNDEFINED_ERROR,
+        ],
+    )
     def test_client_withdraw_exceptions_get_balance(self, exception_code):
         # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
@@ -474,15 +616,19 @@
         delta_correct_withdraw = 100.0
 
         # record
         self.auth_source.login.side_effect = [
             OperationResponse(OperationResponse.SUCCEED, session_id),
-            OperationResponse(OperationResponse.SUCCEED, session_id)
+            OperationResponse(OperationResponse.SUCCEED, session_id),
         ]
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
         self.data_source.withdraw.return_value = OperationResponse(exception_code, None)
-        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)
+        self.data_source.get_balance.return_value = OperationResponse(
+            OperationResponse.SUCCEED, start_balance
+        )
 
         # Arrange_2
         client = Client(self.auth_source, self.data_source)
         a = client.login(correct_login, correct_password)
         client.logout(a)
@@ -494,7 +640,8 @@
 
         # act
         balance_after_withdraw = Client.get_balance(a)
 
         # assert
-        assert balance_after_withdraw == start_balance, \
-            "After not logged withdraw the balance was changed"
+        assert (
+            balance_after_withdraw == start_balance
+        ), "After not logged withdraw the balance was changed"
would reformat HW6_prepared\tests\ru\hse\client\TestServerlessClientIntegrationData.py
--- HW6_prepared\src\ru\hse\IAuthorizationSource.py	2026-11-30 05:27:16+00:00
+++ HW6_prepared\src\ru\hse\IAuthorizationSource.py	2026-12-11 23:01:16.983635+00:00
@@ -16,6 +16,6 @@
     def logout(self, login: str, active_session: int) -> OperationResponse:
         pass
 
     @abstractmethod
     def ping(self, host: str, retry_count: int) -> bool:
-        pass
\ No newline at end of file
+        pass
would reformat HW6_prepared\src\ru\hse\IAuthorizationSource.py
--- HW6_prepared\src\ru\hse\OperationResponse.py	2026-12-11 19:41:36+00:00
+++ HW6_prepared\src\ru\hse\OperationResponse.py	2026-12-11 23:01:17.151637+00:00
@@ -1,9 +1,10 @@
 import base64
 import pickle  # nosec B403 - only serialization with dumps.
 from io import BytesIO
 from typing import Any, ClassVar
+
 
 class OperationResponse:
     # Константы кодов
     SUCCEED = 0
     ALREADY_LOGGED = 1
@@ -45,11 +46,11 @@
             else:
                 sb += "|2|" + self._response_to_string(self.body)
         return sb
 
     @classmethod
-    def from_string(cls, string: str) -> 'OperationResponse':
+    def from_string(cls, string: str) -> "OperationResponse":
         try:
             parts = string.split("|", 2)
             if len(parts) == 1:
                 code = int(parts[0])
                 if code >= 0:
@@ -83,11 +84,11 @@
             cls.INCORRECT_SESSION: "INCORRECT SESSION NUMBER",
             cls.NO_MONEY: "NOT ENOUGH MONEYS ON BALANCE",
             cls.ENCODING_ERROR: "ENCODING CANNOT BE MADE",
             cls.ALREADY_INITIATED: "ACCOUNT WAS ALREADY INITIATED",
             cls.NULL_ARGUMENT: "Null argument is prohibited",
-            cls.CONNECTION_ERROR: "No connection to server"
+            cls.CONNECTION_ERROR: "No connection to server",
         }
         return messages.get(code, f"CODE_{code}")
 
     def __str__(self) -> str:
         sb = self.code_to_error_message(self.code)
@@ -98,11 +99,11 @@
 
     @staticmethod
     def _response_to_string(obj: Any) -> str:
         try:
             serialized = pickle.dumps(obj)
-            return base64.b64encode(serialized).decode('utf-8')
+            return base64.b64encode(serialized).decode("utf-8")
         except Exception as e:
             raise RuntimeError(f"Serialization error: {e}")
 
     @staticmethod
     def _response_from_string(string: str) -> Any:
@@ -114,17 +115,38 @@
             java_obj = load(file_like)
             return java_obj.value
         except Exception as e:
             raise RuntimeError(f"Deserialization error: {e}")
 
+
 # Инициализация статических экземпляров после определения класса
-OperationResponse.ACCOUNT_MANAGER_RESPONSE = OperationResponse(OperationResponse.ALREADY_LOGGED, None)
-OperationResponse.NO_USER_INCORRECT_PASSWORD_RESPONSE = OperationResponse(OperationResponse.NO_USER_INCORRECT_PASSWORD, None)
-OperationResponse.UNDEFINED_ERROR_RESPONSE = OperationResponse(OperationResponse.UNDEFINED_ERROR, None)
-OperationResponse.NOT_LOGGED_RESPONSE = OperationResponse(OperationResponse.NOT_LOGGED, None)
-OperationResponse.INCORRECT_SESSION_RESPONSE = OperationResponse(OperationResponse.INCORRECT_SESSION, None)
+OperationResponse.ACCOUNT_MANAGER_RESPONSE = OperationResponse(
+    OperationResponse.ALREADY_LOGGED, None
+)
+OperationResponse.NO_USER_INCORRECT_PASSWORD_RESPONSE = OperationResponse(
+    OperationResponse.NO_USER_INCORRECT_PASSWORD, None
+)
+OperationResponse.UNDEFINED_ERROR_RESPONSE = OperationResponse(
+    OperationResponse.UNDEFINED_ERROR, None
+)
+OperationResponse.NOT_LOGGED_RESPONSE = OperationResponse(
+    OperationResponse.NOT_LOGGED, None
+)
+OperationResponse.INCORRECT_SESSION_RESPONSE = OperationResponse(
+    OperationResponse.INCORRECT_SESSION, None
+)
 OperationResponse.SUCCEED_RESPONSE = OperationResponse(OperationResponse.SUCCEED, None)
-OperationResponse.NO_MONEY_RESPONSE = OperationResponse(OperationResponse.NO_MONEY, None)
-OperationResponse.ENCODING_ERROR_RESPONSE = OperationResponse(OperationResponse.ENCODING_ERROR, None)
-OperationResponse.ALREADY_INITIATED_RESPONSE = OperationResponse(OperationResponse.ALREADY_INITIATED, None)
-OperationResponse.NULL_ARGUMENT_EXCEPTION = OperationResponse(OperationResponse.NULL_ARGUMENT, None)
-OperationResponse.CONNECTION_ERROR_RESPONSE = OperationResponse(OperationResponse.CONNECTION_ERROR, None)
\ No newline at end of file
+OperationResponse.NO_MONEY_RESPONSE = OperationResponse(
+    OperationResponse.NO_MONEY, None
+)
+OperationResponse.ENCODING_ERROR_RESPONSE = OperationResponse(
+    OperationResponse.ENCODING_ERROR, None
+)
+OperationResponse.ALREADY_INITIATED_RESPONSE = OperationResponse(
+    OperationResponse.ALREADY_INITIATED, None
+)
+OperationResponse.NULL_ARGUMENT_EXCEPTION = OperationResponse(
+    OperationResponse.NULL_ARGUMENT, None
+)
+OperationResponse.CONNECTION_ERROR_RESPONSE = OperationResponse(
+    OperationResponse.CONNECTION_ERROR, None
+)
would reformat HW6_prepared\src\ru\hse\OperationResponse.py

Oh no! 💥 💔 💥
11 files would be reformatted, 5 files would be left unchanged.

````

## Flake8

Command: `'HW6_prepared\.venv\Scripts\python.exe' -m flake8 src --extend-ignore=CCR001`

Exit code: **1**

````text
src\ru\hse\IAccountDataSource.py:17:13: W292 no newline at end of file
src\ru\hse\IAuthorizationSource.py:21:13: W292 no newline at end of file
src\ru\hse\OperationResponse.py:6:1: E302 expected 2 blank lines, found 1
src\ru\hse\OperationResponse.py:120:1: E305 expected 2 blank lines after class or function definition, found 1
src\ru\hse\OperationResponse.py:120:89: E501 line too long (102 > 88 characters)
src\ru\hse\OperationResponse.py:121:89: E501 line too long (125 > 88 characters)
src\ru\hse\OperationResponse.py:122:89: E501 line too long (103 > 88 characters)
src\ru\hse\OperationResponse.py:123:89: E501 line too long (93 > 88 characters)
src\ru\hse\OperationResponse.py:124:89: E501 line too long (107 > 88 characters)
src\ru\hse\OperationResponse.py:126:89: E501 line too long (89 > 88 characters)
src\ru\hse\OperationResponse.py:127:89: E501 line too long (101 > 88 characters)
src\ru\hse\OperationResponse.py:128:89: E501 line too long (107 > 88 characters)
src\ru\hse\OperationResponse.py:129:89: E501 line too long (100 > 88 characters)
src\ru\hse\OperationResponse.py:130:89: E501 line too long (105 > 88 characters)
src\ru\hse\OperationResponse.py:130:106: W292 no newline at end of file
src\ru\hse\client\AccountManager.py:13:89: E501 line too long (93 > 88 characters)
src\ru\hse\client\AccountManager.py:43:89: E501 line too long (90 > 88 characters)
src\ru\hse\client\AccountManager.py:44:89: E501 line too long (93 > 88 characters)
src\ru\hse\client\AccountManager.py:52:89: E501 line too long (107 > 88 characters)
src\ru\hse\client\AccountManager.py:56:89: E501 line too long (115 > 88 characters)
src\ru\hse\client\AccountManager.py:73:89: E501 line too long (107 > 88 characters)
src\ru\hse\client\AccountManager.py:78:89: E501 line too long (135 > 88 characters)
src\ru\hse\client\AccountManager.py:93:89: E501 line too long (108 > 88 characters)
src\ru\hse\client\AccountManager.py:144:89: E501 line too long (107 > 88 characters)
src\ru\hse\client\AccountManager.py:148:89: E501 line too long (104 > 88 characters)
src\ru\hse\client\ApiClient.py:33:89: E501 line too long (103 > 88 characters)
src\ru\hse\client\ApiClient.py:36:89: E501 line too long (102 > 88 characters)
src\ru\hse\client\ApiClient.py:48:89: E501 line too long (89 > 88 characters)
src\ru\hse\client\Client.py:103:28: W292 no newline at end of file

````

## Cognitive complexity

Command: `'HW6_prepared\.venv\Scripts\python.exe' -m flake8 src --select=CCR001 --max-cognitive-complexity=7`

Exit code: **0**

````text

````

## Pyrefly

Command: `pyrefly check`

Exit code: **0**

````text
 INFO Checking project configured at `HW6_prepared\pyrefly.toml`
 WARN Cannot find type stubs for module `requests` [untyped-import]
 --> src\ru\hse\client\ApiClient.py:6:8
  |
6 | import requests
  |        ^^^^^^^^
  Hint: install the `types-requests` package
 INFO 0 errors (1 warning)

````

## Vulture

Command: `'HW6_prepared\.venv\Scripts\python.exe' -m vulture src vulture_whitelist.py`

Exit code: **0**

````text

````

## Bandit

Command: `'HW6_prepared\.venv\Scripts\python.exe' -m bandit -r src`

Exit code: **1**

````text
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.11.9
[manager]	WARNING	Test in comment: only is not a test name or id, ignoring
[manager]	WARNING	Test in comment: serialization is not a test name or id, ignoring
[manager]	WARNING	Test in comment: with is not a test name or id, ignoring
[manager]	WARNING	Test in comment: dumps is not a test name or id, ignoring
[manager]	WARNING	Test in comment: ping is not a test name or id, ignoring
[manager]	WARNING	Test in comment: without is not a test name or id, ignoring
[manager]	WARNING	Test in comment: a is not a test name or id, ignoring
[manager]	WARNING	Test in comment: shell is not a test name or id, ignoring
[manager]	WARNING	Test in comment: validated is not a test name or id, ignoring
[manager]	WARNING	Test in comment: host is not a test name or id, ignoring
[manager]	WARNING	Test in comment: no is not a test name or id, ignoring
[manager]	WARNING	Test in comment: shell is not a test name or id, ignoring
Run started:2026-12-11 23:01:26.046830+00:00

Test results:
>> Issue: [B107:hardcoded_password_default] Possible hardcoded password: ''
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b107_hardcoded_password_default.html
   Location: src\ru\hse\client\AccountManager.py:23:4
22	    @staticmethod
23	    def get_encoded_password(password: str = "") -> Optional[str]:
24	        return f"encoded_{password}" if password else None
25	

--------------------------------------------------

Code scanned:
	Total lines of code: 517
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 3

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 1
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 1
		High: 0
Files skipped (0):

````

## Pytest

Command: `'HW6_prepared\.venv\Scripts\python.exe' -m pytest -q`

Exit code: **0**

````text
.......................................................................  [100%]
71 passed in 16.03s

````

## Vulture tests — diagnostic

Command: `'HW6_prepared\.venv\Scripts\python.exe' -m vulture tests`

Exit code: **3**

````text
tests\ru\hse\client\TestServerClientSystem.py:27: unused method 'server_for_tests' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:21: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:26: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:43: unused variable 'encodedIncorrect' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:47: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:76: unused variable 'encodedIncorrect' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:80: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:101: unused variable 'encodedIncorrect' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:105: unused attribute 'side_effect' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:133: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:137: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:138: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:157: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:161: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:162: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:185: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:189: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:190: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:212: unused variable 'manager' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:318: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:324: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:325: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:38: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:69: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:109: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:136: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:137: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:169: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:218: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:249: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:23: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:27: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:48: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:52: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:68: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:72: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:73: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:74: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:92: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:96: unused attribute 'side_effect' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:118: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:122: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:123: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:144: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:148: unused attribute 'activeSession' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:165: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:169: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:170: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:190: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:194: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:195: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:214: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:218: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:219: unused attribute 'side_effect' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:22: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:27: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:28: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:44: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:49: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:50: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:51: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:78: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:83: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:84: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:107: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:112: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:113: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:129: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:134: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:135: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:136: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:153: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:159: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:160: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:161: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:184: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:190: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:191: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:192: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:193: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:194: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:223: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:228: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:229: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:253: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:259: unused attribute 'side_effect' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:263: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:264: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:265: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:292: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:293: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:319: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:320: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:321: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:339: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:347: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:348: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:349: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:351: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:371: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:376: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:377: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:378: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:400: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:406: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:407: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:408: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:409: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:410: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:437: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:443: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:444: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:471: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:477: unused attribute 'side_effect' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:481: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:482: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:483: unused attribute 'return_value' (60% confidence)

````

## Bandit tests — diagnostic

Command: `'HW6_prepared\.venv\Scripts\python.exe' -m bandit -r tests`

Exit code: **1**

````text
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.11.9
Run started:2026-12-11 23:01:45.374237+00:00

Test results:
>> Issue: [B404:blacklist] Consider possible security implications associated with the subprocess module.
   Severity: Low   Confidence: High
   CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_imports.html#b404-import-subprocess
   Location: tests\ru\hse\client\TestServerClientSystem.py:5:0
4	import pytest
5	from subprocess import Popen, PIPE
6	from pathlib import Path

--------------------------------------------------
>> Issue: [B607:start_process_with_partial_path] Starting a process with a partial executable path
   Severity: Low   Confidence: High
   CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b607_start_process_with_partial_path.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:38:18
37	
38	        process = Popen(
39	            ["java", "-jar", jar_path.name],
40	            cwd=str(server_dir),
41	            stdin=PIPE,
42	            stdout=PIPE,
43	            stderr=PIPE,
44	            text=True,
45	        )
46	

--------------------------------------------------
>> Issue: [B603:subprocess_without_shell_equals_true] subprocess call - check for execution of untrusted input.
   Severity: Low   Confidence: High
   CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b603_subprocess_without_shell_equals_true.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:38:18
37	
38	        process = Popen(
39	            ["java", "-jar", jar_path.name],
40	            cwd=str(server_dir),
41	            stdin=PIPE,
42	            stdout=PIPE,
43	            stderr=PIPE,
44	            text=True,
45	        )
46	

--------------------------------------------------
>> Issue: [B110:try_except_pass] Try, Except, Pass detected.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b110_try_except_pass.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:61:8
60	                process.stdin.flush()
61	        except Exception:
62	            pass
63	

--------------------------------------------------
>> Issue: [B110:try_except_pass] Try, Except, Pass detected.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b110_try_except_pass.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:73:16
72	                    process.kill()
73	                except Exception:
74	                    pass
75	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:88:8
87	        #assert
88	        assert account is not None
89	        assert isinstance(account.active_session, int)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:89:8
88	        assert account is not None
89	        assert isinstance(account.active_session, int)
90	        assert account.active_session >= 0

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:90:8
89	        assert isinstance(account.active_session, int)
90	        assert account.active_session >= 0
91	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:105:8
104	        #assert
105	        assert account is not None
106	        assert isinstance(account.active_session, int)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:106:8
105	        assert account is not None
106	        assert isinstance(account.active_session, int)
107	        assert account.active_session >= 0

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:107:8
106	        assert isinstance(account.active_session, int)
107	        assert account.active_session >= 0
108	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:20:27
19	        correct_login = "user"
20	        correct_password = "somePassword"
21	        encoded_password = AccountManager.get_encoded_password(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:35:8
34	        #assert
35	        assert account is not None, "Account is null after succeed login"
36	        assert account.active_session == correct_session, "Account session is incorrect"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:36:8
35	        assert account is not None, "Account is null after succeed login"
36	        assert account.active_session == correct_session, "Account session is incorrect"
37	        assert len(account_manager.get_exceptions()) == 0, "Exceptions should be empty after successful login"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:37:8
36	        assert account.active_session == correct_session, "Account session is incorrect"
37	        assert len(account_manager.get_exceptions()) == 0, "Exceptions should be empty after successful login"
38	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'wrongPassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:42:29
41	        correct_login = "user"
42	        incorrect_password = "wrongPassword"  # Исправлено: должно отличаться от корректного пароля в коде Java (в оригинале оба были somePassword)
43	        encodedIncorrect = AccountManager.get_encoded_password(incorrect_password) if hasattr(AccountManager,

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:62:8
61	        #assert
62	        assert account is None, "Account is not null after login with invalid credentials"
63	        assert len(exceptions) == 1, "AccountManager contains 0 or >1 exceptions after incorrect credentials login"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:63:8
62	        assert account is None, "Account is not null after login with invalid credentials"
63	        assert len(exceptions) == 1, "AccountManager contains 0 or >1 exceptions after incorrect credentials login"
64	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:67:12
66	            response = exc.response
67	            assert response.code == OperationResponse.NO_USER_INCORRECT_PASSWORD, "Response code is not INCORRECT CREDENTIALS after incorrect credentials call for login"
68	            assert response.body is None, "Response body is not null after incorrect credentials call of login"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:68:12
67	            assert response.code == OperationResponse.NO_USER_INCORRECT_PASSWORD, "Response code is not INCORRECT CREDENTIALS after incorrect credentials call for login"
68	            assert response.body is None, "Response body is not null after incorrect credentials call of login"
69	        else:

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:75:29
74	        correct_login = "user"
75	        incorrect_password = "somePassword"
76	        encodedIncorrect = "mocked_encoded"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:91:8
90	        # Asserts
91	        assert account is None, "Account не должен быть создан при уже существующей авторизации"
92	        assert len(exceptions) == 1, "Количество ошибок должно быть ровно 1"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:92:8
91	        assert account is None, "Account не должен быть создан при уже существующей авторизации"
92	        assert len(exceptions) == 1, "Количество ошибок должно быть ровно 1"
93	        assert isinstance(exc, OperationException), "Исключение должно быть типа OperationException"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:93:8
92	        assert len(exceptions) == 1, "Количество ошибок должно быть ровно 1"
93	        assert isinstance(exc, OperationException), "Исключение должно быть типа OperationException"
94	        assert exc.response.body == correct_session, f"Session_id в ответе отличается от {correct_session}"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:94:8
93	        assert isinstance(exc, OperationException), "Исключение должно быть типа OperationException"
94	        assert exc.response.body == correct_session, f"Session_id в ответе отличается от {correct_session}"
95	        assert exc.response.code == OperationResponse.ALREADY_LOGGED, "Неверный код ошибки ALREADY_LOGGED"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:95:8
94	        assert exc.response.body == correct_session, f"Session_id в ответе отличается от {correct_session}"
95	        assert exc.response.code == OperationResponse.ALREADY_LOGGED, "Неверный код ошибки ALREADY_LOGGED"
96	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:100:29
99	        correct_login = "user"
100	        incorrect_password = "somePassword"
101	        encodedIncorrect = "mocked_encoded"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:119:8
118	        # Asserts аналогичны предыдущему тесту с поправкой на локальный кеш:
119	        assert account is None, "Account is not null after already logged state from local cache for login"
120	        assert len(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:120:8
119	        assert account is None, "Account is not null after already logged state from local cache for login"
120	        assert len(
121	            exceptions) == 1, "AccountManager contains 0 or >1 errors after already logged state from local cache for login"
122	        assert isinstance(exc,

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:122:8
121	            exceptions) == 1, "AccountManager contains 0 or >1 errors after already logged state from local cache for login"
122	        assert isinstance(exc,
123	                          OperationException), "Response is null after already logged state from local cache for login"
124	        assert exc.response.body == correct_session, "Response body is equal to already logged session after already logged state from local cache for login"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:124:8
123	                          OperationException), "Response is null after already logged state from local cache for login"
124	        assert exc.response.body == correct_session, "Response body is equal to already logged session after already logged state from local cache for login"
125	        assert exc.response.code == OperationResponse.ALREADY_LOGGED, "Response code is not ALREADY LOGGED after already logged state from local cache for login"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:125:8
124	        assert exc.response.body == correct_session, "Response body is equal to already logged session after already logged state from local cache for login"
125	        assert exc.response.code == OperationResponse.ALREADY_LOGGED, "Response code is not ALREADY LOGGED after already logged state from local cache for login"
126	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:132:27
131	        correct_login = "user"
132	        correct_password = "somePassword"
133	        encoded_password = AccountManager.get_encoded_password(correct_password)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:148:8
147	        # assert
148	        assert logout_result is True, "False returned after succeed call of logout on correct state and credentials"
149	        assert len(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:149:8
148	        assert logout_result is True, "False returned after succeed call of logout on correct state and credentials"
149	        assert len(
150	            account_manager.get_exceptions()) == 0, "Exceptions happens during succeed call of logout on correct state and credentials"
151	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:156:27
155	        correct_login = "user"
156	        correct_password = "somePassword"
157	        encoded_password = AccountManager.get_encoded_password(correct_password)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:173:8
172	        # assert
173	        assert logout_result is False, "Logout result is true for not_logged code from remote server during logout"
174	        assert len(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:174:8
173	        assert logout_result is False, "Logout result is true for not_logged code from remote server during logout"
174	        assert len(
175	            account_manager.get_exceptions()) == 1, "There are 0 or >1 exceptions for not_logged code from remote server during logout"
176	        assert exc.response is not None, "Response is null for not_logged code from remote server during logout"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:176:8
175	            account_manager.get_exceptions()) == 1, "There are 0 or >1 exceptions for not_logged code from remote server during logout"
176	        assert exc.response is not None, "Response is null for not_logged code from remote server during logout"
177	        assert exc.response.body is None, "Response body is null for NOT LOGGED not_logged code from remote server during logout"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:177:8
176	        assert exc.response is not None, "Response is null for not_logged code from remote server during logout"
177	        assert exc.response.body is None, "Response body is null for NOT LOGGED not_logged code from remote server during logout"
178	        assert exc.response.code == OperationResponse.NOT_LOGGED, "Response code is not NOT LOGGED not_logged code from remote server during logout"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:178:8
177	        assert exc.response.body is None, "Response body is null for NOT LOGGED not_logged code from remote server during logout"
178	        assert exc.response.code == OperationResponse.NOT_LOGGED, "Response code is not NOT LOGGED not_logged code from remote server during logout"
179	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:184:27
183	        correct_login = "user"
184	        correct_password = "somePassword"
185	        encoded_password = AccountManager.get_encoded_password(correct_password)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:202:8
201	        # assert
202	        assert logout_result is False, "Logout result is true for logout call with no account in cache"
203	        assert len(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:203:8
202	        assert logout_result is False, "Logout result is true for logout call with no account in cache"
203	        assert len(
204	            account_manager.get_exceptions()) == 1, "There are 0 or >1 exceptions for logout call with no account in cache"
205	        assert exc.response is not None, "Response is null for logout call with no account in cache"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:205:8
204	            account_manager.get_exceptions()) == 1, "There are 0 or >1 exceptions for logout call with no account in cache"
205	        assert exc.response is not None, "Response is null for logout call with no account in cache"
206	        assert exc.response.body is None, "Response body is not null for logout call with no account in cache"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:206:8
205	        assert exc.response is not None, "Response is null for logout call with no account in cache"
206	        assert exc.response.body is None, "Response body is not null for logout call with no account in cache"
207	        assert exc.response.code == OperationResponse.NOT_LOGGED, "Response code is not NOT LOGGED for logout call with no account in cache"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:207:8
206	        assert exc.response.body is None, "Response body is not null for logout call with no account in cache"
207	        assert exc.response.code == OperationResponse.NOT_LOGGED, "Response code is not NOT LOGGED for logout call with no account in cache"
208	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:220:8
219	        exc = excinfo.value
220	        assert exc is not None, "Exception is null after account manager init with first null argument"
221	        assert exc.response is not None, "Exception response is null after account manager init with first null argument"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:221:8
220	        assert exc is not None, "Exception is null after account manager init with first null argument"
221	        assert exc.response is not None, "Exception response is null after account manager init with first null argument"
222	        assert exc.response.code == OperationResponse.NULL_ARGUMENT, \

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:222:8
221	        assert exc.response is not None, "Exception response is null after account manager init with first null argument"
222	        assert exc.response.code == OperationResponse.NULL_ARGUMENT, \
223	            "Exception response code is not NULL ARGUMENT after account manager init with first null argument"
224	        assert exc.response.body is None, \

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:224:8
223	            "Exception response code is not NULL ARGUMENT after account manager init with first null argument"
224	        assert exc.response.body is None, \
225	            "Exception response body is not null after account manager init with first null argument"
226	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:235:8
234	        exc = excinfo.value
235	        assert exc is not None, "Exception is null after account manager init with second null argument"
236	        assert exc.response is not None, "Exception response is null after account manager init with second null argument"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:236:8
235	        assert exc is not None, "Exception is null after account manager init with second null argument"
236	        assert exc.response is not None, "Exception response is null after account manager init with second null argument"
237	        assert exc.response.code == OperationResponse.NULL_ARGUMENT, \

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:237:8
236	        assert exc.response is not None, "Exception response is null after account manager init with second null argument"
237	        assert exc.response.code == OperationResponse.NULL_ARGUMENT, \
238	            "Exception response code is not NULL ARGUMENT after account manager init with second null argument"
239	        assert exc.response.body is None, \

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:239:8
238	            "Exception response code is not NULL ARGUMENT after account manager init with second null argument"
239	        assert exc.response.body is None, \
240	            "Exception response body is not null after account manager init with second null argument"
241	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:250:8
249	        exc = excinfo.value
250	        assert exc is not None, "Exception is null after account manager init with both null arguments"
251	        assert exc.response is not None, "Exception response is null after account manager init with both null arguments"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:251:8
250	        assert exc is not None, "Exception is null after account manager init with both null arguments"
251	        assert exc.response is not None, "Exception response is null after account manager init with both null arguments"
252	        assert exc.response.code == OperationResponse.NULL_ARGUMENT, \

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:252:8
251	        assert exc.response is not None, "Exception response is null after account manager init with both null arguments"
252	        assert exc.response.code == OperationResponse.NULL_ARGUMENT, \
253	            "Exception response code is not NULL ARGUMENT after account manager init with both null arguments"
254	        assert exc.response.body is None, \

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:254:8
253	            "Exception response code is not NULL ARGUMENT after account manager init with both null arguments"
254	        assert exc.response.body is None, \
255	            "Exception response body is not null after account manager init with both null arguments"
256	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:269:8
268	        # Assert
269	        assert account is None, "Account is not null after login call with first null argument"
270	        assert len(exceptions) == 1, \

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:270:8
269	        assert account is None, "Account is not null after login call with first null argument"
270	        assert len(exceptions) == 1, \
271	            "There are 0 or >1 exceptions after login call with first null argument"
272	        assert exc.response is not None, \

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:272:8
271	            "There are 0 or >1 exceptions after login call with first null argument"
272	        assert exc.response is not None, \
273	            "Exception response is null after login call with first null argument"
274	        assert exc.response.code == OperationResponse.NULL_ARGUMENT, \

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:274:8
273	            "Exception response is null after login call with first null argument"
274	        assert exc.response.code == OperationResponse.NULL_ARGUMENT, \
275	            "Exception response code is not NULL ARGUMENT after login call with first null argument"
276	        assert exc.response.body is None, \

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:276:8
275	            "Exception response code is not NULL ARGUMENT after login call with first null argument"
276	        assert exc.response.body is None, \
277	            "Exception response body is not null after login call with first null argument"
278	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:290:8
289	        # assert
290	        assert account is None, "Account is not null after login call with second null argument"
291	        assert len(exceptions) == 1, "There are 0 or >1 exceptions after login call with second null argument"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:291:8
290	        assert account is None, "Account is not null after login call with second null argument"
291	        assert len(exceptions) == 1, "There are 0 or >1 exceptions after login call with second null argument"
292	        assert exc.response is not None, "Exception response is null after login call with second null argument"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:292:8
291	        assert len(exceptions) == 1, "There are 0 or >1 exceptions after login call with second null argument"
292	        assert exc.response is not None, "Exception response is null after login call with second null argument"
293	        assert exc.response.code == OperationResponse.NULL_ARGUMENT, "Exception response code is not NULL ARGUMENT after login call with second null argument"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:293:8
292	        assert exc.response is not None, "Exception response is null after login call with second null argument"
293	        assert exc.response.code == OperationResponse.NULL_ARGUMENT, "Exception response code is not NULL ARGUMENT after login call with second null argument"
294	        assert exc.response.body is None, "Exception response body is not null after login call with second null argument"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:294:8
293	        assert exc.response.code == OperationResponse.NULL_ARGUMENT, "Exception response code is not NULL ARGUMENT after login call with second null argument"
294	        assert exc.response.body is None, "Exception response body is not null after login call with second null argument"
295	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:307:8
306	        # assert
307	        assert not logout_result, "Logout result is true after logout call with null argument"
308	        assert len(exceptions) == 1, "There are 0 or >1 exceptions after logout call with null argument"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:308:8
307	        assert not logout_result, "Logout result is true after logout call with null argument"
308	        assert len(exceptions) == 1, "There are 0 or >1 exceptions after logout call with null argument"
309	        assert exc.response is not None, "Exception response is null after logout call with null argument"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:309:8
308	        assert len(exceptions) == 1, "There are 0 or >1 exceptions after logout call with null argument"
309	        assert exc.response is not None, "Exception response is null after logout call with null argument"
310	        assert exc.response.code == OperationResponse.NULL_ARGUMENT, "Exception response code is not NULL ARGUMENT after logout call with null argument"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:310:8
309	        assert exc.response is not None, "Exception response is null after logout call with null argument"
310	        assert exc.response.code == OperationResponse.NULL_ARGUMENT, "Exception response code is not NULL ARGUMENT after logout call with null argument"
311	        assert exc.response.body is None, "Exception response body is not null after logout call with null argument"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:311:8
310	        assert exc.response.code == OperationResponse.NULL_ARGUMENT, "Exception response code is not NULL ARGUMENT after logout call with null argument"
311	        assert exc.response.body is None, "Exception response body is not null after logout call with null argument"
312	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:317:27
316	        correct_login = "user"
317	        correct_password = "somePassword"
318	        encoded_password = AccountManager.get_encoded_password(correct_password)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:338:8
337	        # assert
338	        assert not logout_result, "logout result is true for logout call with server answer INCORRECT SESSION"
339	        assert len(exceptions) == 1, "There are 0 or >1 exceptions for logout call with server answer INCORRECT SESSION"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:339:8
338	        assert not logout_result, "logout result is true for logout call with server answer INCORRECT SESSION"
339	        assert len(exceptions) == 1, "There are 0 or >1 exceptions for logout call with server answer INCORRECT SESSION"
340	        assert exc.response is not None, "Exception response is null for logout call with server answer INCORRECT SESSION"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:340:8
339	        assert len(exceptions) == 1, "There are 0 or >1 exceptions for logout call with server answer INCORRECT SESSION"
340	        assert exc.response is not None, "Exception response is null for logout call with server answer INCORRECT SESSION"
341	        assert exc.response.code == OperationResponse.INCORRECT_SESSION, "Exception response code is not INCORRECT SESSION for logout call with server answer INCORRECT SESSION"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:341:8
340	        assert exc.response is not None, "Exception response is null for logout call with server answer INCORRECT SESSION"
341	        assert exc.response.code == OperationResponse.INCORRECT_SESSION, "Exception response code is not INCORRECT SESSION for logout call with server answer INCORRECT SESSION"
342	        assert exc.response.body is None, "Exception response body is not null for logout call with server answer INCORRECT SESSION"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:342:8
341	        assert exc.response.code == OperationResponse.INCORRECT_SESSION, "Exception response code is not INCORRECT SESSION for logout call with server answer INCORRECT SESSION"
342	        assert exc.response.body is None, "Exception response body is not null for logout call with server answer INCORRECT SESSION"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:27:8
26	        #assert
27	        assert response is not None, "Deposit function return is null for connection error"
28	        assert response.code == OperationResponse.CONNECTION_ERROR, "Error code incorrect during deposit"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:28:8
27	        assert response is not None, "Deposit function return is null for connection error"
28	        assert response.code == OperationResponse.CONNECTION_ERROR, "Error code incorrect during deposit"
29	        assert response.body is None, "Body should be null for connection error"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:29:8
28	        assert response.code == OperationResponse.CONNECTION_ERROR, "Error code incorrect during deposit"
29	        assert response.body is None, "Body should be null for connection error"
30	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:49:8
48	        #assert
49	        assert response is not None, "Response is null for correct deposit"
50	        assert response.code == OperationResponse.SUCCEED, "Response code is not succeed for correct deposit"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:50:8
49	        assert response is not None, "Response is null for correct deposit"
50	        assert response.code == OperationResponse.SUCCEED, "Response code is not succeed for correct deposit"
51	        assert response.body is not None, "Response data field is null for correct deposit"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:51:8
50	        assert response.code == OperationResponse.SUCCEED, "Response code is not succeed for correct deposit"
51	        assert response.body is not None, "Response data field is null for correct deposit"
52	        assert isinstance(response.body, float), "Response data field value has incorrect type for correct deposit"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:52:8
51	        assert response.body is not None, "Response data field is null for correct deposit"
52	        assert isinstance(response.body, float), "Response data field value has incorrect type for correct deposit"
53	        assert math.isclose(response.body, delta_correct,

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:53:8
52	        assert isinstance(response.body, float), "Response data field value has incorrect type for correct deposit"
53	        assert math.isclose(response.body, delta_correct,
54	                            rel_tol=1e-3), "Returned balance after correct deposit is not equal to value added by deposit"
55	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:81:8
80	        code_message = OperationResponse.code_to_error_message(exception_code)
81	        assert response is not None, f"Response is null on deposit with system code({code_message})"
82	        assert response.code == exception_code, f"Response return value is not expected system code for incorrect deposit ({code_message})"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:82:8
81	        assert response is not None, f"Response is null on deposit with system code({code_message})"
82	        assert response.code == exception_code, f"Response return value is not expected system code for incorrect deposit ({code_message})"
83	        assert response.body is None, f"Reponse data field is not null for server code where it needs to be so({code_message})"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:83:8
82	        assert response.code == exception_code, f"Response return value is not expected system code for incorrect deposit ({code_message})"
83	        assert response.body is None, f"Reponse data field is not null for server code where it needs to be so({code_message})"
84	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:97:8
96	        #assert
97	        assert response is not None, "Response is not null for withdraw on not connected account"
98	        assert response.code == OperationResponse.CONNECTION_ERROR, "Response code is not connection error for not connected account and withdraw call"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:98:8
97	        assert response is not None, "Response is not null for withdraw on not connected account"
98	        assert response.code == OperationResponse.CONNECTION_ERROR, "Response code is not connection error for not connected account and withdraw call"
99	        assert response.body is None, "Response code is not null for withdraw on not connected account"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:99:8
98	        assert response.code == OperationResponse.CONNECTION_ERROR, "Response code is not connection error for not connected account and withdraw call"
99	        assert response.body is None, "Response code is not null for withdraw on not connected account"
100	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:120:8
119	        # Assert
120	        assert response is not None, "Response is null for too-much call on withdraw"
121	        assert response.code == OperationResponse.NO_MONEY, "Response code is not NO_MONEY for too-much withdraw call"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:121:8
120	        assert response is not None, "Response is null for too-much call on withdraw"
121	        assert response.code == OperationResponse.NO_MONEY, "Response code is not NO_MONEY for too-much withdraw call"
122	        assert math.isclose(response.body, init_balance,

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:122:8
121	        assert response.code == OperationResponse.NO_MONEY, "Response code is not NO_MONEY for too-much withdraw call"
122	        assert math.isclose(response.body, init_balance,
123	                            rel_tol=1e-3), "Response data is not a start balance for NO_MONEY on too-much withdraw"
124	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:149:8
148	        #assert
149	        assert response is not None, "Response is null for correct withdraw"
150	        assert response.code == OperationResponse.SUCCEED, "Response code is not Succeed for correct withdraw"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:150:8
149	        assert response is not None, "Response is null for correct withdraw"
150	        assert response.code == OperationResponse.SUCCEED, "Response code is not Succeed for correct withdraw"
151	        assert response.body is not None, "Response data is null when it needs to be not-null for correct withdraw"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:151:8
150	        assert response.code == OperationResponse.SUCCEED, "Response code is not Succeed for correct withdraw"
151	        assert response.body is not None, "Response data is null when it needs to be not-null for correct withdraw"
152	        assert isinstance(response.body, float), "Response data type is not Double as expected for correct withdraw"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:152:8
151	        assert response.body is not None, "Response data is null when it needs to be not-null for correct withdraw"
152	        assert isinstance(response.body, float), "Response data type is not Double as expected for correct withdraw"
153	        assert math.isclose(response.body, delta_correct_deposit - delta_correct_withdraw, rel_tol=1e-3), \

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:153:8
152	        assert isinstance(response.body, float), "Response data type is not Double as expected for correct withdraw"
153	        assert math.isclose(response.body, delta_correct_deposit - delta_correct_withdraw, rel_tol=1e-3), \
154	            "Withdraw result is not equal to deposit-withdraw for correct withdraw"
155	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:180:8
179	        #assert
180	        assert response is not None, (
181	            f"Response is null for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
182	        )
183	        assert response.code == exception_code, (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:183:8
182	        )
183	        assert response.code == exception_code, (
184	            f"Response code is not equal to server code for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
185	        )
186	        assert response.body is None, (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:186:8
185	        )
186	        assert response.body is None, (
187	            f"Withdraw result body not null for server code {OperationResponse.code_to_error_message(exception_code)}"
188	        )
189	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:201:8
200	        #assert
201	        assert response is not None, (
202	            "Response is null for getBalance on not connected account"
203	        )
204	        assert response.code == OperationResponse.CONNECTION_ERROR, (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:204:8
203	        )
204	        assert response.code == OperationResponse.CONNECTION_ERROR, (
205	            f"Expected CONNECTION_ERROR but got Connection error in getBalance test"
206	        )
207	        assert response.body is None, (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:207:8
206	        )
207	        assert response.body is None, (
208	            "Response data body should be None when no dataSource initialized"
209	        )
210	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:228:8
227	
228	        assert response is not None, "Response is null for correct getBalance"
229	        assert response.code == OperationResponse.SUCCEED, "Response code is not succeed for correct getBalance"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:229:8
228	        assert response is not None, "Response is null for correct getBalance"
229	        assert response.code == OperationResponse.SUCCEED, "Response code is not succeed for correct getBalance"
230	        assert response.body is not None, "Response data is null where it needs to be not null for correct getBalance"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:230:8
229	        assert response.code == OperationResponse.SUCCEED, "Response code is not succeed for correct getBalance"
230	        assert response.body is not None, "Response data is null where it needs to be not null for correct getBalance"
231	        assert isinstance(response.body, float), "Response data have incorrect type for correct getBalance"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:231:8
230	        assert response.body is not None, "Response data is null where it needs to be not null for correct getBalance"
231	        assert isinstance(response.body, float), "Response data have incorrect type for correct getBalance"
232	        assert math.isclose(response.body, init_balance,

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:232:8
231	        assert isinstance(response.body, float), "Response data have incorrect type for correct getBalance"
232	        assert math.isclose(response.body, init_balance,
233	                            rel_tol=1e-3), "Response data is not equal to balance according to correct getBalance"
234	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:260:8
259	        #assert
260	        assert response is not None, f"Response is null for getBalance with server code {OperationResponse.code_to_error_message(exception_code)}"
261	        assert response.code == exception_code, f"Response code is not equal to server code for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:261:8
260	        assert response is not None, f"Response is null for getBalance with server code {OperationResponse.code_to_error_message(exception_code)}"
261	        assert response.code == exception_code, f"Response code is not equal to server code for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
262	        assert response.body is None, f"Response data is not null for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:262:8
261	        assert response.code == exception_code, f"Response code is not equal to server code for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
262	        assert response.body is None, f"Response data is not null for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
263	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:272:8
271	        #assert
272	        assert correct_login == account.get_login(), "account login is not equal to passed throw constructor"

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:22:27
21	        correct_login = "someLogin"
22	        correct_password = "somePassword"
23	        encoded_password = AccountManager.get_encoded_password(correct_password)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:36:8
35	        #assert
36	        assert account is not None, "Account is null after succeed login"
37	        assert account.active_session == session_id, "Active session incorrect after correct login"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:37:8
36	        assert account is not None, "Account is null after succeed login"
37	        assert account.active_session == session_id, "Active session incorrect after correct login"
38	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:47:27
46	        correct_login = "someLogin"
47	        correct_password = "somePassword"
48	        encoded_password = AccountManager.get_encoded_password(correct_password)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:62:8
61	        #assert
62	        assert excinfo.value.response.code == exception_code, "Exception code is not relevant to server answer"
63	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:67:27
66	        correct_login = "someLogin"
67	        correct_password = "somePassword"
68	        encoded_password = AccountManager.get_encoded_password(correct_password)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:86:8
85	        #assert
86	        assert a is not None, "Login - logout - login sequence needs to be succeed but it is not"
87	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:91:27
90	        correct_login = "someLogin"
91	        correct_password = "somePassword"
92	        encoded_password = AccountManager.get_encoded_password(correct_password)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:111:8
110	        exc = excinfo.value
111	        assert exc.response.code == OperationResponse.ALREADY_LOGGED, "Logout failed after succeed local login"
112	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:117:27
116	        correct_login = "someLogin"
117	        correct_password = "somePassword"
118	        encoded_password = AccountManager.get_encoded_password(correct_password)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:136:8
135	        #assert
136	        assert exc is not None, "server returned not logged logout is not resulted by non-empty exeption"
137	        assert exc.response is not None, "server returned not logged logout causes null response"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:137:8
136	        assert exc is not None, "server returned not logged logout is not resulted by non-empty exeption"
137	        assert exc.response is not None, "server returned not logged logout causes null response"
138	        assert exc.response.code == OperationResponse.NOT_LOGGED, "server returned not logged logout causes non NOT LOGGER return code"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:138:8
137	        assert exc.response is not None, "server returned not logged logout causes null response"
138	        assert exc.response.code == OperationResponse.NOT_LOGGED, "server returned not logged logout causes non NOT LOGGER return code"
139	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:143:27
142	        correct_login = "someLogin"
143	        correct_password = "somePassword"
144	        encoded_password = AccountManager.get_encoded_password(correct_password)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:157:8
156	        exc = exc_info.value
157	        assert exc is not None, "not logged logout is not resulted by non-empty exeption"
158	        assert exc.response is not None, "not logged logout causes null response"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:158:8
157	        assert exc is not None, "not logged logout is not resulted by non-empty exeption"
158	        assert exc.response is not None, "not logged logout causes null response"
159	        assert exc.response.code == OperationResponse.NOT_LOGGED, "not logged logout causes non NOT LOGGER return code"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:159:8
158	        assert exc.response is not None, "not logged logout causes null response"
159	        assert exc.response.code == OperationResponse.NOT_LOGGED, "not logged logout causes non NOT LOGGER return code"
160	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:164:27
163	        correct_login = "someLogin"
164	        correct_password = "somePassword"
165	        encoded_password = AccountManager.get_encoded_password(correct_password)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:180:8
179	        # assert
180	        assert result is True, "Logout not succeed but it tends to be so"
181	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:189:27
188	        correct_login = "someLogin"
189	        correct_password = "somePassword"
190	        encoded_password = AccountManager.get_encoded_password(correct_password)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:207:8
206	        exc = exc_info.value
207	        assert exc.response is not None, "Exception responce object is null after incorrect login"
208	        assert exc.response.code == exception_code, "Exception code is not relevant to server answer"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:208:8
207	        assert exc.response is not None, "Exception responce object is null after incorrect login"
208	        assert exc.response.code == exception_code, "Exception code is not relevant to server answer"
209	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:213:27
212	        correct_login = "someLogin"
213	        correct_password = "somePassword"
214	        encoded_password = AccountManager.get_encoded_password(correct_password)  # Предположим, что метод get_encoded_password имитирован или существует в классе (используется как есть)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:236:8
235	        #assert
236	        assert exc is not None, "second attempt logout is not resulted by non-empty exeption"
237	        assert exc.response is not None, "second attempt logout causes null response"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:237:8
236	        assert exc is not None, "second attempt logout is not resulted by non-empty exeption"
237	        assert exc.response is not None, "second attempt logout causes null response"
238	        assert exc.response.code == OperationResponse.NOT_LOGGED, "second attempt logout causes non NOT LOGGER return code"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:238:8
237	        assert exc.response is not None, "second attempt logout causes null response"
238	        assert exc.response.code == OperationResponse.NOT_LOGGED, "second attempt logout causes non NOT LOGGER return code"

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:21:27
20	        correct_login = "someLogin"
21	        correct_password = "somePassword"
22	        encoded_password = AccountManager.get_encoded_password(correct_password)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:38:8
37	        #assert (сохраняем оригинальный текст)
38	        assert start_balance == ret_balance, "Start balance not equal to expected one"
39	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:43:27
42	        correct_login = "someLogin"
43	        correct_password = "somePassword"
44	        encoded_password = AccountManager.get_encoded_password(correct_password)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:66:8
65	        #assert (сохраняем оригинальный текст)
66	        assert exc.response is not None, "Exception responce is null during incorrect getBalance"
67	        assert exc.response.code == OperationResponse.NOT_LOGGED, "Exception code is not relevant to server answer during incorrect getBalance"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:67:8
66	        assert exc.response is not None, "Exception responce is null during incorrect getBalance"
67	        assert exc.response.code == OperationResponse.NOT_LOGGED, "Exception code is not relevant to server answer during incorrect getBalance"
68	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:77:27
76	        correct_login = "someLogin"
77	        correct_password = "somePassword"
78	        encoded_password = AccountManager.get_encoded_password(correct_password)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:100:8
99	            exception_code)  # сохраняем оригинальное имя метода codeToErrorMessage как есть
100	        assert exc.response is not None, f"Exception responce is null during exceptio({error_message}) on getBalance"
101	        assert exc.response.code == exception_code, f"Exception code is not relevant to server answer during exceptio({error_message}) on getBalance"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:101:8
100	        assert exc.response is not None, f"Exception responce is null during exceptio({error_message}) on getBalance"
101	        assert exc.response.code == exception_code, f"Exception code is not relevant to server answer during exceptio({error_message}) on getBalance"
102	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:106:27
105	        correct_login = "someLogin"
106	        correct_password = "somePassword"
107	        encoded_password = AccountManager.get_encoded_password(correct_password)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:123:8
122	        #assert
123	        assert ret_balance == delta_correct_deposit, "returned balance after correct deposit not equal to expected one"
124	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:128:27
127	        correct_login = "someLogin"
128	        correct_password = "somePassword"
129	        encoded_password = AccountManager.get_encoded_password(correct_password)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:147:8
146	        #assert
147	        assert ret_balance == delta_correct_deposit, "getBalance after correct deposit not equal to expected one"
148	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:152:27
151	        correct_login = "someLogin"
152	        correct_password = "somePassword"
153	        encoded_password = AccountManager.get_encoded_password(correct_password)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:176:8
175	        #assert
176	        assert exc.response is not None, "Exception responce is null for exception on incorrect deposit"
177	        assert exc.response.code == OperationResponse.NOT_LOGGED, (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:177:8
176	        assert exc.response is not None, "Exception responce is null for exception on incorrect deposit"
177	        assert exc.response.code == OperationResponse.NOT_LOGGED, (
178	            "Exception code is not relevant to server answer for exception on incorrect deposit")
179	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:183:27
182	        correct_login = "someLogin"
183	        correct_password = "somePassword"
184	        encoded_password = AccountManager.get_encoded_password(correct_password)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:212:8
211	        # assert
212	        assert start_balance == balance_after, "After not logged deposit balance was changed"
213	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:222:27
221	        correct_login = "someLogin"
222	        correct_password = "somePassword"
223	        encoded_password = AccountManager.get_encoded_password(correct_password)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:242:8
241	        # assert
242	        assert exception_code == exc.response.code, "Exception code is not relevant to server answer"
243	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:252:27
251	        correct_login = "someLogin"
252	        correct_password = "somePassword"
253	        encoded_password = AccountManager.get_encoded_password(correct_password)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:281:8
280	        # assert
281	        assert start_balance == balance_after_deposit, "After unsucceed not logged deposit balance was changed"
282	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:286:27
285	        correct_login = "someLogin"
286	        correct_password = "somePassword"
287	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:306:8
305	        # assert
306	        assert exception.response is not None, "Response is null for no-money call of withdraw"
307	        assert exception.response.code == OperationResponse.NO_MONEY, "Return code is not NO MONEY for no-money call of withdraw"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:307:8
306	        assert exception.response is not None, "Response is null for no-money call of withdraw"
307	        assert exception.response.code == OperationResponse.NO_MONEY, "Return code is not NO MONEY for no-money call of withdraw"
308	        assert exception.response.body == initial_balance, "Response body does not contain initial balance for no-money call of withdraw"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:308:8
307	        assert exception.response.code == OperationResponse.NO_MONEY, "Return code is not NO MONEY for no-money call of withdraw"
308	        assert exception.response.body == initial_balance, "Response body does not contain initial balance for no-money call of withdraw"
309	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:313:27
312	        correct_login = "someLogin"
313	        correct_password = "somePassword"
314	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:333:8
332	        # assert
333	        assert actual_balance == deposit_amount - withdraw_amount, "Incorrect balance after successful withdraw"
334	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:338:27
337	        correct_login = "someLogin"
338	        correct_password = "somePassword"
339	        encoded_password = AccountManager.get_encoded_password(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:364:8
363	        #assert (сохранён оригинальный assert-текст)
364	        assert ret_balance == (
365	                    delta_deposit - delta_withdraw), "getBalance after correct withdraw not equal to expected one"
366	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:370:27
369	        correct_login = "someLogin"
370	        correct_password = "somePassword"
371	        encoded_password = AccountManager.get_encoded_password(correct_password)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:392:8
391	        #assert
392	        assert exc.response is not None, "Exception responce is null after exception(\"+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+\") for withdraw"
393	        assert exc.response.code == OperationResponse.NOT_LOGGED, \

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:393:8
392	        assert exc.response is not None, "Exception responce is null after exception(\"+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+\") for withdraw"
393	        assert exc.response.code == OperationResponse.NOT_LOGGED, \
394	            "Exception code is not relevant to server answer after exception(\"+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+\") for withdraw"
395	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:399:27
398	        correct_login = "someLogin"
399	        correct_password = "somePassword"
400	        encoded_password = AccountManager.get_encoded_password(correct_password)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:426:8
425	        #assert
426	        assert balance_after == start_balance, "After not logged withdraw balance was changed"
427	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:436:27
435	        correct_login = "someLogin"
436	        correct_password = "somePassword"
437	        encoded_password = AccountManager.get_encoded_password(correct_password)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:457:8
456	        # assert
457	        assert exc.response is not None, \
458	            f"Exception response is null for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
459	        assert exc.response.code == exception_code, \

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:459:8
458	            f"Exception response is null for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
459	        assert exc.response.code == exception_code, \
460	            f"Exception code is not relevant to server answer for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
461	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:470:27
469	        correct_login = "someLogin"
470	        correct_password = "somePassword"
471	        encoded_password = AccountManager.get_encoded_password(correct_password)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:499:8
498	        # assert
499	        assert balance_after_withdraw == start_balance, \
500	            "After not logged withdraw the balance was changed"

--------------------------------------------------

Code scanned:
	Total lines of code: 947
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 0

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 182
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 33
		High: 149
Files skipped (0):

````

## Summary

| Check | Exit code | Required |
|---|---:|---|
| Black | 1 | yes |
| Flake8 | 1 | yes |
| Cognitive complexity | 0 | yes |
| Pyrefly | 0 | yes |
| Vulture | 0 | yes |
| Bandit | 1 | yes |
| Pytest | 0 | yes |
| Vulture tests — diagnostic | 3 | diagnostic |
| Bandit tests — diagnostic | 1 | diagnostic |
