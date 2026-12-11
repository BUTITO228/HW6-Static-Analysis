import os
import shutil
import time
from pathlib import Path
from subprocess import PIPE, STDOUT, Popen, TimeoutExpired
from uuid import uuid4

import pytest
import requests

from ru.hse.client.Client import Client


def _wait_for_server(process: Popen, url: str, timeout_s: float) -> None:
    deadline = time.monotonic() + timeout_s
    while time.monotonic() < deadline:
        if process.poll() is not None:
            raise RuntimeError(f"Java server exited with status {process.returncode}")
        try:
            response = requests.get(url, timeout=0.5)
        except requests.RequestException:
            response = None
        if response is not None and response.ok and "Server is online" in response.text:
            return
        time.sleep(0.1)
    raise RuntimeError(f"Server did not start on {url} within {timeout_s}s")


class TestServerClientSystem:
    @pytest.fixture(scope="module", autouse=True)
    def server_for_tests(self, tmp_path_factory):
        if os.getenv("SERVER_URL"):
            yield
            return

        java = shutil.which("java")
        if java is None:
            pytest.fail("Java 21 is required to run the system tests.")
        project_root = Path(__file__).resolve().parents[4]
        jar_path = project_root / "server" / "HomeTask04Java.jar"
        work_dir = tmp_path_factory.mktemp("java-server")
        log_path = work_dir / "server.log"

        with log_path.open("wb") as log:
            with Popen(
                [str(Path(java).resolve()), "-jar", str(jar_path)],
                cwd=work_dir,
                stdin=PIPE,
                stdout=log,
                stderr=STDOUT,
                text=True,
            ) as process:
                try:
                    _wait_for_server(process, "http://127.0.0.1:7000/", timeout_s=12)
                    yield
                except RuntimeError as error:
                    server_log = log_path.read_text(encoding="utf-8", errors="replace")
                    raise RuntimeError(f"{error}\n{server_log}") from error
                finally:
                    self._stop_server(process)

    @staticmethod
    def _stop_server(process: Popen) -> None:
        try:
            process.communicate("stop\n", timeout=5)
        except TimeoutExpired:
            process.terminate()
            try:
                process.communicate(timeout=3)
            except TimeoutExpired:
                process.kill()
                process.communicate()

    def setup_method(self):
        self.client = Client(os.getenv("SERVER_URL") or "http://127.0.0.1:7000", None)

    def test_client_register_success(self):
        # arrange
        rand_value = uuid4().hex[:16]
        login = f"loginRegisterCorrect_{rand_value}"

        # act
        account = self.client.register(login, "somePassword")

        # assert
        assert account is not None
        assert isinstance(account.active_session, int)
        assert account.active_session >= 0

        self.client.logout(account)

    def test_client_login_success(self):
        # arrange
        rand_value = uuid4().hex[:16]
        login = f"loginCorrectForRelogin_{rand_value}"
        account = self.client.register(login, "somePassword")
        self.client.logout(account)

        # act
        account = self.client.login(login, "somePassword")

        # assert
        assert account is not None
        assert isinstance(account.active_session, int)
        assert account.active_session >= 0

        self.client.logout(account)
