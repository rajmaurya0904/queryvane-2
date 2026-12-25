"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import queryvane_2


def test_version_is_set() -> None:
    assert queryvane_2.__version__
