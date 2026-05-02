import subprocess
from collections.abc import Callable
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
MAIN_SOURCE = ROOT / "main.codon"


@pytest.fixture
def run_cat() -> Callable[[list[str]], subprocess.CompletedProcess[str]]:
    """main.codon を codon run で起動する関数を返す"""

    def _run_cat(
        arguments: list[str],
        *,
        stdin_text: str = "",
        check: bool = True,
    ) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            ["codon", "run", str(MAIN_SOURCE), *arguments],
            cwd=ROOT,
            input=stdin_text,
            capture_output=True,
            text=True,
            check=check,
        )

    return _run_cat


@pytest.fixture
def run_cat_with_file(
    run_cat: Callable[[list[str]], subprocess.CompletedProcess[str]],
    tmp_path: Path,
) -> Callable[[list[str], str], subprocess.CompletedProcess[str]]:
    """一時ファイルを作って main.codon を起動する関数を返す"""

    def _run_cat_with_file(
        arguments: list[str],
        contents: str,
        *,
        check: bool = True,
    ) -> subprocess.CompletedProcess[str]:
        input_path = tmp_path / "input.txt"
        input_path.write_text(contents, encoding="utf-8")
        return run_cat([*arguments, str(input_path)], check=check)

    return _run_cat_with_file
