"""Log file analysis utilities.

Parses plain-text log files and produces a summary count of log
levels (ERROR, WARNING, INFO) along with the matching lines.
"""

from collections import Counter
from pathlib import Path

LOG_LEVELS = ("ERROR", "WARNING", "INFO")


def read_log_lines(file_path: str) -> list:
    """Read a log file and return its lines as a list of strings.

    Args:
        file_path: path to the log file.

    Returns:
        list[str]: lines from the file, with trailing newlines stripped.

    Raises:
        FileNotFoundError: if the file does not exist.
    """
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"Log file not found: {file_path}")
    with path.open("r", encoding="utf-8") as log_file:
        return [line.rstrip("\n") for line in log_file]


def count_log_levels(lines: list) -> dict:
    """Count occurrences of each known log level in a list of lines.

    Args:
        lines: log lines to scan.

    Returns:
        dict[str, int]: count of lines per log level.
    """
    counts = Counter()
    for line in lines:
        for level in LOG_LEVELS:
            if level in line:
                counts[level] += 1
                break
    return dict(counts)


def filter_by_level(lines: list, level: str) -> list:
    """Return only the lines containing a specific log level.

    Args:
        lines: log lines to scan.
        level: the log level to filter for (e.g. "ERROR").

    Returns:
        list[str]: matching lines.
    """
    return [line for line in lines if level in line]


def summarize_log(file_path: str) -> dict:
    """Produce a full summary of a log file: counts and error lines.

    Args:
        file_path: path to the log file.

    Returns:
        dict: contains "counts" (dict) and "errors" (list of error lines).
    """
    lines = read_log_lines(file_path)
    return {
        "counts": count_log_levels(lines),
        "errors": filter_by_level(lines, "ERROR"),
    }
