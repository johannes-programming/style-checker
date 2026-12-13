"""Run the package as a module."""

from __future__ import annotations

__all__: list[str] = ["main"]

import sys

from style_checker import main

if __name__ == "__main__":
    sys.exit(main())
