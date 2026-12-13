"""Check example fixtures against their expected diagnostics."""

__all__: list[str] = ["TestExample"]

import contextlib
import enum
import io
import os
import tempfile
import tomllib
import unittest
from functools import cached_property
from pathlib import Path
from typing import Any, Self

import style_checker


class Cfg(enum.Enum):
    """Load and materialize the test fixture configuration."""

    cfg = None

    @cached_property
    def data(self: Self, /) -> dict[str, Any]:
        """Load the TOML fixture definitions."""
        return tomllib.loads(
            (Path(__file__).parent / "testdata.toml").read_text(),
        )

    @staticmethod
    def make_file(*, file: str, root: Path, text: str) -> None:
        """Write a fixture file under the temporary root."""
        part: str
        path: Path
        path = root
        for part in file.split("/"):
            path = path / part
        path.write_bytes(text.encode("utf-8"))


class TestExample(unittest.TestCase):
    """Check the expected outputs of the example fixtures."""

    def go(self: Self, file: Path, /) -> None:
        """Run an example fixture and compare its output."""
        calldata: dict[str, Any]
        exception: ExceptionGroup[Exception] | None
        expected: str
        stdout: io.StringIO
        calldata = tomllib.loads((file.parent / "call.toml").read_text())
        stdout = io.StringIO()
        with contextlib.redirect_stdout(stdout):
            try:
                style_checker.run(
                    str(file.parent / "**" / "*.py"),
                    **calldata,
                )
            except ExceptionGroup as eg:
                exception = eg
            else:
                exception = None
        expected = file.read_text(encoding="utf-8")
        self.assertEqual(stdout.getvalue(), expected)
        self.assertEqual(exception is None, not expected)

    def go_testdata(
        self: Self,
        /,
        *,
        ans: list[str],
        call: dict[str, Any],
        code: dict[str, Any],
    ) -> None:
        """Materialize and check an inline test fixture."""
        exception: ExceptionGroup | None
        stdout: io.StringIO
        tmp: Path
        tmp_: str
        x: str
        y: str
        stdout = io.StringIO()
        with (
            contextlib.redirect_stdout(stdout),
            tempfile.TemporaryDirectory() as tmp_,
        ):
            tmp = Path(tmp_)
            for x, y in code.items():
                Cfg.make_file(text=y, file=x, root=tmp)
            try:
                style_checker.run(
                    str(tmp / "**" / "*.py"),
                    **call,
                )
            except ExceptionGroup as eg:
                exception = eg
            else:
                exception = None
            self.assertEqual(exception is None, not ans)
            self.assertEqual(ans, stdout.getvalue())

    def test_example(self: Self, /) -> None:
        # This is the example runner itself: it discovers all fixtures
        # and checks their output and exception status.
        """Check all directory-based fixtures."""
        file: Path
        for file in (Path(__file__).parent / "examples").rglob("ans.txt"):
            with self.subTest(key=os.path.basename(file.parent)):
                self.go(file)

    def test_testdata(self: Self, /) -> None:
        """Check all inline TOML fixtures."""
        x: str
        y: dict[str, Any]
        for x, y in Cfg.cfg.data.items():
            with self.subTest(key=x):
                self.go_testdata(**y)


if __name__ == "__main__":
    unittest.main()
