"""Demonstrate the locally modified termcolor package."""

from pathlib import Path

import termcolor
from termcolor import colored, status

print("Loaded from:", Path(termcolor.__file__).resolve())
print(colored("Original colored() still works.", "cyan", force_color=True))
print(status("Library installed in editable mode.", force_color=True))
print(status("Review findings before using a package.", "warning", force_color=True))
print(status("Example error message.", "error", force_color=True))
print("Plain output:", status("Colours disabled.", no_color=True))
