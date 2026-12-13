#!/usr/bin/env python3
"""
Check module-level and function-local variable declaration style rules.

Rule implemented
----------------
At module level and inside every ``def`` or ``async def``:

* local variables that are bound by assignment-like syntax in that function
    must first be declared with a bare type annotation, e.g. ``count: int``;
* those declarations must form one block at the beginning of the function
    body (an optional docstring and interleaved classes are permitted);
* declarations must not assign a value;
* declaration names must be in alphabetical order;
* ``Final`` annotations are initialized in place at namespace indentation,
    after the declaration block or later, and are not declarations;
* the first non-declaration occurrence of each local variable must be a binding
    occurrence, not a read;
* every function parameter must have a type annotation;
* every function definition must have a return type annotation;
* function parameters must not be reassigned.

Function parameters, ``global`` names, and ``nonlocal`` names are exempt from
local-variable declarations.
Nested functions/classes are checked independently and their bodies are not
treated as part of the enclosing function.

Each distinct file, physical line, and rule produces one report message.
"""

from __future__ import annotations

__all__: list[str] = [
    "main",
    "parse_args",
    "run",
]

import argparse
import sys
from importlib import metadata
from typing import TYPE_CHECKING, Any, Final, TextIO

import filelisting
from open_arg import open_arg

from style_checker import _declarations

if TYPE_CHECKING:
    from collections import abc

ERRMSG_DEFAULT: Final[str] = "{file}:{line}:{rule}: {desc}!\n"


def main(args: abc.Iterable[str] | None = None) -> int:
    """Run the command-line entry point and return its exit status."""
    include: abc.Sequence[str]
    kwargs: dict[str, Any]
    space: argparse.Namespace
    try:
        space = parse_args(args)
        kwargs = vars(space)
        include = kwargs.pop("include")
        run(*include, **kwargs)
    except SystemExit as exit:
        if isinstance(exit.code, int):
            return int(exit.code)
        else:
            return int(bool(exit.code))
    except BaseException:
        return 1
    else:
        return 0


def parse_args(args: abc.Iterable[str] | None = None) -> argparse.Namespace:
    """Parse command-line arguments for the checker."""
    parser: argparse.ArgumentParser
    version: str
    parser = argparse.ArgumentParser(
        add_help=False,
        description="Check module and function variable declaration style.",
        fromfile_prefix_chars="@",
    )
    parser.add_argument(
        "--exclude",
        action="append",
        default=[],
        help="exclude files",
        metavar="exclude",
    )
    parser.add_argument(
        "--ignore",
        action="append",
        default=[],
        help=("ignore a rule or family; empty mark ignores all (repeatable)"),
        metavar="mark",
    )
    parser.add_argument(
        "--outfile",
        default="-",
        help="write the report to this file, stdout being designated by the default of '-'",
    )
    parser.add_argument(
        "--outmsg",
        default=ERRMSG_DEFAULT,
        help="format each message, including its separator",
    )
    version = "%(prog)s, version " + metadata.version("style-checker")
    parser.add_argument(
        "-V",
        "--version",
        action="version",
        help="print the version and abort",
        version=version,
    )
    parser.add_argument(
        "-h",
        "--help",
        action="help",
        help="print this message and abort",
    )
    parser.add_argument(
        "include",
        nargs="*",
        help="Python source files to check",
    )
    return parser.parse_args(args)


def run(
    *include: str,
    exclude: abc.Iterable[str] = (),
    ignore: abc.Iterable[str] = (),
    outfile: str = "-",
    outmsg: str = ERRMSG_DEFAULT,
    property_decorators: abc.Iterable[str] = (),
) -> None:
    """Run the checker over the requested files."""
    exceptions: list[Exception]
    file: str
    files: list[str]
    ignored: frozenset[str]
    line: str
    properties: frozenset[str]
    stream: TextIO
    files = filelisting.file_list(*include, exclude=exclude)
    ignored = frozenset(ignore)
    properties = frozenset(property_decorators)

    exceptions = []
    with open_arg(outfile, "w", encoding="utf-8", newline="\n") as stream:
        for file in files:
            for line in _declarations.scan(
                file,
                errmsg=outmsg,
                ignore=ignored,
                property_decorators=properties,
            ):
                stream.write(line)
                exceptions.append(Exception(line))
    if exceptions:
        raise ExceptionGroup(
            "Style violated!",
            exceptions,
        )


if __name__ == "__main__":
    sys.exit(main())
