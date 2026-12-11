"""Run the required checks in order and preserve the actual exit codes/output."""

import argparse
import os
from pathlib import Path
import platform
import shlex
import shutil
import subprocess
import sys


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--root", type=Path, default=Path(__file__).resolve().parents[1]
    )
    parser.add_argument("--output", type=Path, default=Path("reports/factual.md"))
    args = parser.parse_args()
    root = args.root.resolve()
    output = args.output.resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    whitelist = (
        ["vulture_whitelist.py"] if (root / "vulture_whitelist.py").is_file() else []
    )
    checks = [
        ("Black", ["python", "-m", "black", "--check", "--diff", "src", "tests"], (0,)),
        ("Flake8", ["python", "-m", "flake8", "src", "--extend-ignore=CCR001"], (0,)),
        (
            "Cognitive complexity",
            [
                "python",
                "-m",
                "flake8",
                "src",
                "--select=CCR001",
                "--max-cognitive-complexity=7",
            ],
            (0,),
        ),
        ("Pyrefly", ["pyrefly", "check"], (0,)),
        ("Vulture", ["python", "-m", "vulture", "src", *whitelist], (0,)),
        ("Bandit", ["python", "-m", "bandit", "-r", "src"], (0,)),
        ("Pytest", ["python", "-m", "pytest", "-q"], (0,)),
        ("Vulture tests — diagnostic", ["python", "-m", "vulture", "tests"], (0, 3)),
        (
            "Bandit tests — diagnostic",
            ["python", "-m", "bandit", "-r", "tests"],
            (0, 1),
        ),
    ]
    env = os.environ.copy()
    env["PYTHONIOENCODING"] = "utf-8"
    env["PATH"] = os.pathsep.join(
        (str(Path(sys.executable).parent), env.get("PATH", ""))
    )
    results = []
    with output.open("w", encoding="utf-8") as report:
        report.write("# Static analysis — factual report\n\n")
        report.write(f"Python {platform.python_version()} on {platform.system()}\n\n")
        for name, command, expected_codes in checks:
            print(f"\n=== {name} ===", flush=True)
            if command[0] == "python":
                executable = sys.executable
            else:
                executable = shutil.which(command[0], path=env["PATH"]) or command[0]
            try:
                result = subprocess.run(
                    [executable, *command[1:]],
                    cwd=root,
                    env=env,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.STDOUT,
                    text=True,
                    encoding="utf-8",
                    errors="replace",
                    check=False,
                )
                code, log = result.returncode, result.stdout
            except OSError as exc:
                code, log = 127, str(exc)
            print(log, flush=True)
            print(f"Exit code: {code}", flush=True)
            results.append((name, code, expected_codes))
            report.write(
                f"## {name}\n\nCommand: `{shlex.join(command)}`\n\n"
                f"Exit code: **{code}**\n\n````text\n{log}\n````\n\n"
            )
            report.flush()
        report.write("## Summary\n\n| Check | Exit code | Required |\n|---|---:|---|\n")
        for name, code, expected_codes in results:
            required = "yes" if expected_codes == (0,) else "diagnostic"
            report.write(f"| {name} | {code} | {required} |\n")
    summary_path = os.getenv("GITHUB_STEP_SUMMARY")
    if summary_path:
        with Path(summary_path).open("a", encoding="utf-8") as summary:
            summary.write(output.read_text(encoding="utf-8"))
    return int(any(code not in expected_codes for _, code, expected_codes in results))


if __name__ == "__main__":
    sys.stdout.reconfigure(errors="backslashreplace")
    raise SystemExit(main())
