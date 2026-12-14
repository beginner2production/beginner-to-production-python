"""Course-wide pytest settings.

Before you start a phase project, its acceptance tests skip themselves, so a
run like `pytest phases/*/project` can end with "no tests ran" (exit code 5).
That's not a failure, so we report it as success. This keeps CI green on a
fresh copy of the course.
"""

from __future__ import annotations

import pytest

NO_TESTS_COLLECTED = 5


def pytest_sessionfinish(session: pytest.Session, exitstatus: int) -> None:
    if exitstatus == NO_TESTS_COLLECTED:
        session.exitstatus = 0
