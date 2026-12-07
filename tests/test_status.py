from __future__ import annotations

import pytest

from termcolor import status


@pytest.mark.parametrize(
    "level, code",
    [("success", "32"), ("warning", "33"), ("error", "31")],
)
def test_status_colors(level: str, code: str) -> None:
    assert status("Ready", level, force_color=True) == (
        f"\x1b[1;{code}m[{level.upper()}] Ready\x1b[0m"
    )


def test_status_no_color_takes_priority() -> None:
    assert status("Ready", no_color=True, force_color=True) == "[SUCCESS] Ready"


def test_status_converts_objects() -> None:
    assert status(42, no_color=True) == "[SUCCESS] 42"


def test_status_rejects_unknown_level() -> None:
    with pytest.raises(ValueError, match="Unknown status level"):
        status("Ready", "unknown")
