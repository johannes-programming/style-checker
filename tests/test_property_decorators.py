"""Check additional property decorator names through the Python API."""

__all__: list[str] = ["TestPropertyDecorators"]

import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from typing import Self

import style_checker


class TestPropertyDecorators(unittest.TestCase):
    """Exercise configurable property decorator names."""

    def test_api(self: Self, /) -> None:
        """Check property decorator configuration through the API."""
        directory: str
        file: Path
        files: list[str]
        name: str
        names: tuple[str, ...]
        output: io.StringIO
        source: str
        source = (
            '__all__: list[str] = ["C"]\n\n'
            "class C:\n"
            "    @computed_field\n"
            '    def value(self: "C") -> int:\n'
            "        return 0\n"
            "    @custom.descriptors.property_like\n"
            '    def other(self: "C") -> int:\n'
            "        return 0\n"
        )
        names = ("computed_field", "custom.descriptors.property_like")
        with tempfile.TemporaryDirectory() as directory:
            files = []
            for name in ("a.py", "b.py"):
                file = Path(directory) / name
                file.write_text(source, encoding="utf-8")
                files.append(str(file))
            output = io.StringIO()
            with (
                contextlib.redirect_stdout(output),
                self.assertRaises(ExceptionGroup),
            ):
                style_checker.run(
                    *files,
                    outmsg="{rule}\n",
                    ignore=["DOC-ONCE"],
                    property_decorators=(name for name in names),
                )
            self.assertEqual(output.getvalue(), "DEF-PROP\n" * 4)
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(
                    style_checker.main(["--ignore=DOC-ONCE", *files]), 0
                )
