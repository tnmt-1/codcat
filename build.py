#!/usr/bin/env python3

import re
import shutil
import subprocess
import tempfile
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MAIN_PATH = ROOT / "main.codon"
PYPROJECT_PATH = ROOT / "pyproject.toml"
OUTPUT_PATH = ROOT / "codcat"


def _load_version() -> str:
    """Load the project version from pyproject.toml.

    Returns:
        The project version string.

    Raises:
        RuntimeError: If pyproject.toml does not define project.version.
    """
    with PYPROJECT_PATH.open("rb") as stream:
        pyproject = tomllib.load(stream)

    try:
        return pyproject["project"]["version"]
    except KeyError as error:
        raise RuntimeError("pyproject.toml does not define project.version") from error


def _build_binary(version: str) -> int:
    """Build the versioned Codon binary.

    Args:
        version: Version string to inject into the Codon source.

    Returns:
        The Codon build process return code.

    Raises:
        RuntimeError: If the VERSION placeholder cannot be found.
    """
    with tempfile.TemporaryDirectory() as temp_dir:
        temp_path = Path(temp_dir)
        source_path = temp_path / "app.py"

        shutil.copyfile(MAIN_PATH, source_path)

        contents = source_path.read_text(encoding="utf-8")
        updated_contents, count = re.subn(
            r'^VERSION = "codcat [^"]*"$',
            f'VERSION = "codcat {version}"',
            contents,
            count=1,
            flags=re.MULTILINE,
        )

        if count != 1:
            raise RuntimeError("could not find VERSION placeholder in app.py")

        source_path.write_text(updated_contents, encoding="utf-8")

        completed = subprocess.run(
            ["codon", "build", "-release", "-o", str(OUTPUT_PATH), "app.py"],
            cwd=temp_path,
        )
        return completed.returncode


def main() -> int:
    """Build the packaged cdcat binary.

    Returns:
        The build process return code.
    """
    version = _load_version()
    return _build_binary(version)


if __name__ == "__main__":
    raise SystemExit(main())
