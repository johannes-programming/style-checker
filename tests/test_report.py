"""Check report identity, ordering, and formatting."""

__all__: list[str] = ["TestReport"]

import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from typing import Any, Self

import style_checker


class TestReport(unittest.TestCase):
    """Exercise report formatting and diagnostic identity."""

    def test_custom_punctuation(self: Self, /) -> None:
        """Check custom report punctuation."""
        caught: Any
        directory: str
        expected: list[str]
        output: io.StringIO
        path: Path
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "example.py"
            path.write_text("# before  \nbroken =\n", encoding="utf-8")
            expected = [
                "!LINE-TW: physical lines should not end with trailing whitespace.\n",
                "!SYN-SyntaxError: invalid syntax.\n",
            ]
            output = io.StringIO()
            with (
                contextlib.redirect_stdout(output),
                self.assertRaises(ExceptionGroup) as caught,
            ):
                style_checker.run(str(path), outmsg="!{rule}: {desc}.\n")
            self.assertEqual(output.getvalue(), "".join(expected))
            self.assertEqual(
                [str(exc) for exc in caught.exception.exceptions], expected
            )
            output = io.StringIO()
            with (
                contextlib.redirect_stdout(output),
                self.assertRaises(ExceptionGroup),
            ):
                style_checker.run(str(path))
            expected = [
                f"{path}:1:LINE-TW: physical lines should not end with trailing whitespace!\n",
                f"{path}:2:SYN-SyntaxError: invalid syntax!\n",
            ]
            self.assertEqual(
                output.getvalue(),
                "".join(expected),
            )

    def test_custom_separators(self: Self, /) -> None:
        """Check custom report separators."""
        directory: str
        with tempfile.TemporaryDirectory() as directory:
            self.temp_custom_separators(directory=directory)

    def temp_custom_separators(self: Self, /, *, directory: str) -> None:
        """Exercise report separators in temporary files."""
        args: list[str]
        caught: Any
        expected: list[str]
        outfile: Path
        outmsg: str
        output: io.StringIO
        path: Path
        separator: str
        path = Path(directory) / "example.py"
        outfile = Path(directory) / "report.txt"
        path.write_text("# before  \nbroken =\n", encoding="utf-8")
        for separator in ("", "; ", "\n\n", "\r\n", "\\n"):
            with self.subTest(separator=separator):
                outmsg = "{rule}" + separator
                expected = [
                    rule + separator for rule in ("LINE-TW", "SYN-SyntaxError")
                ]
                self.go_custom_separators(
                    expected=expected,
                    outmsg=outmsg,
                    path=path,
                )
                args = [
                    f"--outmsg={outmsg}",
                    f"--outfile={outfile}",
                    str(path),
                ]
                self.assertEqual(
                    style_checker.main(args),
                    1,
                )
                self.assertEqual(
                    outfile.read_bytes(), "".join(expected).encode()
                )
        # Suppressing the message text does not suppress the violation.
        output = io.StringIO()
        with (
            contextlib.redirect_stdout(output),
            self.assertRaises(ExceptionGroup) as caught,
        ):
            style_checker.run(str(path), outmsg="")
        self.assertEqual(output.getvalue(), "")
        self.assertEqual(
            [str(exc) for exc in caught.exception.exceptions], ["", ""]
        )

    def go_custom_separators(
        self: Self,
        /,
        expected: list[str],
        outmsg: str,
        path: Path,
    ) -> None:
        """Compare output and exceptions for a custom separator."""
        caught: Any
        output: io.StringIO
        output = io.StringIO()
        with (
            contextlib.redirect_stdout(output),
            self.assertRaises(ExceptionGroup) as caught,
        ):
            style_checker.run(str(path), outmsg=outmsg)
        self.assertEqual(output.getvalue(), "".join(expected))
        self.assertEqual(
            [str(exc) for exc in caught.exception.exceptions],
            expected,
        )
