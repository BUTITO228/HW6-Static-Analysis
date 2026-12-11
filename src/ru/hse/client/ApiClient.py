import os
import platform
import re
import shutil

# The system ping command is run with an argument list and no shell.
import subprocess  # nosec B404
from pathlib import Path

import requests

from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.OperationResponse import OperationResponse


class ApiClient(IAccountDataSource, IAuthorizationSource):
    def __init__(self, url: str):
        self.connection_uri = url

    def _post(self, path: str, data: dict) -> OperationResponse:
        try:
            response = requests.post(
                f"{self.connection_uri}{path}",
                json=data,
                headers={"Content-Type": "application/json"},
                timeout=10,
            )
            response.raise_for_status()
            return OperationResponse.from_string(response.text)
        except requests.ConnectionError as exc:
            return OperationResponse(OperationResponse.CONNECTION_ERROR, str(exc))
        except Exception as exc:
            return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(exc))

    def withdraw(self, login: str, session: int, balance: float) -> OperationResponse:
        return self._post(
            "/account/withdraw", {"login": login, "session": session, "amount": balance}
        )

    def deposit(self, login: str, session: int, balance: float) -> OperationResponse:
        return self._post(
            "/account/deposit", {"login": login, "session": session, "amount": balance}
        )

    def get_balance(self, login: str, session: int) -> OperationResponse:
        return self._post("/account/balance", {"login": login, "session": session})

    def register(self, login: str, password: str) -> OperationResponse:
        return self._post("/register", {"login": login, "password": password})

    def login(self, login: str, password: str) -> OperationResponse:
        return self._post("/login", {"login": login, "password": password})

    def logout(self, login: str, active_session: int) -> OperationResponse:
        return self._post(
            "/account/logout", {"login": login, "session": active_session}
        )

    def ping(self, host: str, retry_count: int) -> bool:
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9.:-]*", host):
            return False
        is_windows = platform.system() == "Windows"
        flag = "-n" if is_windows else "-c"
        if is_windows:
            system_root = Path(os.environ.get("SystemRoot", r"C:\Windows"))
            executable = str(system_root / "System32" / "ping.exe")
        else:
            system_path = os.pathsep.join((os.defpath, "/sbin", "/usr/sbin"))
            executable = shutil.which("ping", path=system_path)
        if executable is None:
            return False
        try:
            # The executable comes from system directories and host cannot be an option.
            result = subprocess.run(  # nosec B603
                [executable, flag, str(max(1, retry_count)), host],
                timeout=10,
                check=False,
            )
        except (OSError, subprocess.TimeoutExpired):
            return False
        return result.returncode == 0
