from collections import deque
from threading import Lock
from typing import Optional

from ru.hse.Account import Account
from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.OperationException import OperationException
from ru.hse.OperationResponse import OperationResponse


class AccountManager:
    def __init__(
        self, serv: IAuthorizationSource, server_accounts_data: IAccountDataSource
    ):
        self.server_auth_data: Optional[IAuthorizationSource] = None
        self.server_accounts_data: Optional[IAccountDataSource] = None
        self.exceptions_list: deque[OperationException] = deque()
        self.accounts_lock = Lock()
        self.exceptions_lock = Lock()
        self.active_accounts: dict[str, Account] = {}
        self.init(serv, server_accounts_data)

    @staticmethod
    def get_encoded_password(password: Optional[str] = None) -> Optional[str]:
        return f"encoded_{password}" if password else None

    def init(self, auth_source: IAuthorizationSource, data_source: IAccountDataSource):
        if self.server_auth_data or self.server_accounts_data:
            raise OperationException(
                OperationResponse(code=OperationResponse.ALREADY_INITIATED)
            )
        if not auth_source or not data_source:
            raise OperationException(
                OperationResponse(code=OperationResponse.NULL_ARGUMENT)
            )
        self.server_auth_data = auth_source
        self.server_accounts_data = data_source

    def _record_error(self, response: OperationResponse, allowed: set[int]) -> None:
        if response.code not in allowed:
            response = OperationResponse(OperationResponse.INCORRECT_RESPONSE, response)
        self.register_exception(OperationException(response))

    def _save_account(
        self, login: str, response: OperationResponse
    ) -> Optional[Account]:
        if response.code == OperationResponse.SUCCEED and isinstance(
            response.body, Account
        ):
            self.active_accounts[login] = response.body
            return response.body
        return None

    def register(self, login: str, password: str) -> Optional[Account]:
        hashed = self.get_encoded_password(password)
        if not login or hashed is None:
            self.register_exception(
                OperationException(OperationResponse(OperationResponse.NULL_ARGUMENT))
            )
            return None
        with self.accounts_lock:
            if login in self.active_accounts:
                self.register_exception(
                    OperationException(
                        OperationResponse(OperationResponse.ALREADY_INITIATED)
                    )
                )
                return None
            response = self.call_register(login, hashed)
            account = self._save_account(login, response)
            if account is not None:
                return account
            self._record_error(
                response,
                {
                    OperationResponse.CONNECTION_ERROR,
                    OperationResponse.UNDEFINED_ERROR,
                    OperationResponse.INCORRECT_RESPONSE,
                    OperationResponse.ALREADY_LOGGED,
                },
            )
        return None

    def login(self, login: str, password: str) -> Optional[Account]:
        hashed = self.get_encoded_password(password)
        if not login or hashed is None:
            self.register_exception(
                OperationException(OperationResponse(OperationResponse.NULL_ARGUMENT))
            )
            return None
        with self.accounts_lock:
            active = self.active_accounts.get(login)
            if active is not None:
                self.register_exception(
                    OperationException(
                        OperationResponse(
                            OperationResponse.ALREADY_LOGGED, active.active_session
                        )
                    )
                )
                return None
            response = self.call_login(login, hashed)
            account = self._save_account(login, response)
            if account is not None:
                return account
            self._record_error(
                response,
                {
                    OperationResponse.CONNECTION_ERROR,
                    OperationResponse.UNDEFINED_ERROR,
                    OperationResponse.NO_USER_INCORRECT_PASSWORD,
                    OperationResponse.INCORRECT_RESPONSE,
                    OperationResponse.ALREADY_LOGGED,
                },
            )
        return None

    def _auth_result(
        self, login: str, response: OperationResponse, allowed: set[int]
    ) -> OperationResponse:
        if response.code == OperationResponse.SUCCEED:
            session = response.body
            if isinstance(session, int):
                account = Account(login)
                account.active_session = session
                account.init_data_storage(self.server_accounts_data)
                return OperationResponse(OperationResponse.SUCCEED, account)
        if response.code in allowed:
            return response
        return OperationResponse(OperationResponse.INCORRECT_RESPONSE, response)

    def _auth_source(self) -> IAuthorizationSource:
        if self.server_auth_data is None:
            raise RuntimeError("Authorization source is not initialized")
        return self.server_auth_data

    def call_register(self, login: str, password: str) -> OperationResponse:
        response = self._auth_source().register(login, password)
        return self._auth_result(
            login,
            response,
            {
                OperationResponse.CONNECTION_ERROR,
                OperationResponse.UNDEFINED_ERROR,
                OperationResponse.ALREADY_INITIATED,
            },
        )

    def call_login(self, login: str, password: str) -> OperationResponse:
        response = self._auth_source().login(login, password)
        return self._auth_result(
            login,
            response,
            {
                OperationResponse.CONNECTION_ERROR,
                OperationResponse.UNDEFINED_ERROR,
                OperationResponse.NO_USER_INCORRECT_PASSWORD,
                OperationResponse.ALREADY_LOGGED,
            },
        )

    def call_logout(self, account: Account) -> OperationResponse:
        session = account.get_active_session()
        if session is None:
            return OperationResponse(OperationResponse.NOT_LOGGED)
        response = self._auth_source().logout(account.get_login(), session)
        if response.code in {
            OperationResponse.SUCCEED,
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.UNDEFINED_ERROR,
            OperationResponse.NOT_LOGGED,
            OperationResponse.INCORRECT_SESSION,
        }:
            return response
        return OperationResponse(OperationResponse.INCORRECT_RESPONSE, response)

    def logout(self, account: Account) -> bool:
        if not account or not account.get_login():
            self.register_exception(
                OperationException(OperationResponse(OperationResponse.NULL_ARGUMENT))
            )
            return False
        active_account = self.active_accounts.get(account.get_login())
        if not active_account:
            self.register_exception(
                OperationException(OperationResponse(OperationResponse.NOT_LOGGED))
            )
            return False
        response = self.call_logout(active_account)
        if response.code == OperationResponse.SUCCEED:
            del self.active_accounts[account.get_login()]
            return True
        self._record_error(
            response,
            {
                OperationResponse.CONNECTION_ERROR,
                OperationResponse.UNDEFINED_ERROR,
                OperationResponse.NOT_LOGGED,
                OperationResponse.INCORRECT_SESSION,
                OperationResponse.INCORRECT_RESPONSE,
            },
        )
        return False

    def register_exception(self, exception: OperationException) -> None:
        with self.exceptions_lock:
            self.exceptions_list.append(exception)

    def get_exceptions(self) -> list[OperationException]:
        with self.exceptions_lock:
            return list(self.exceptions_list)
