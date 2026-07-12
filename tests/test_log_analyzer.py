"""Unit tests for the log_analyzer module."""

import pytest

from src.log_analyzer import (
    count_log_levels,
    filter_by_level,
    read_log_lines,
    summarize_log,
)

SAMPLE_LINES = [
    "2026-07-10 10:00:01 INFO Service started",
    "2026-07-10 10:01:15 ERROR Database connection failed",
    "2026-07-10 10:02:30 WARNING High memory usage detected",
    "2026-07-10 10:03:45 ERROR Timeout while calling API",
    "2026-07-10 10:04:00 INFO Health check passed",
]


def test_count_log_levels():
    """count_log_levels correctly tallies each log level."""
    counts = count_log_levels(SAMPLE_LINES)
    assert counts == {"INFO": 2, "ERROR": 2, "WARNING": 1}


def test_filter_by_level():
    """filter_by_level returns only lines matching the given level."""
    errors = filter_by_level(SAMPLE_LINES, "ERROR")
    assert len(errors) == 2
    assert all("ERROR" in line for line in errors)


def test_read_log_lines_missing_file():
    """read_log_lines raises FileNotFoundError for a missing file."""
    with pytest.raises(FileNotFoundError):
        read_log_lines("nonexistent_file.log")


def test_summarize_log(tmp_path):
    """summarize_log returns correct counts and error lines for a real file."""
    log_file = tmp_path / "test.log"
    log_file.write_text("\n".join(SAMPLE_LINES), encoding="utf-8")

    summary = summarize_log(str(log_file))
    assert summary["counts"] == {"INFO": 2, "ERROR": 2, "WARNING": 1}
    assert len(summary["errors"]) == 2
