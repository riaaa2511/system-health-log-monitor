"""Command-line interface for the System Health & Log Monitor.

Usage:
    python -m src.cli health
    python -m src.cli logs --file sample_logs/sample.log
"""

import argparse
import sys

from src.log_analyzer import summarize_log
from src.system_monitor import evaluate_alerts, get_health_snapshot


def run_health_check(threshold: float) -> int:
    """Run a system health check and print results.

    Args:
        threshold: alert threshold percentage.

    Returns:
        int: exit code, 1 if any alert was triggered, else 0.
    """
    snapshot = get_health_snapshot()
    print("System Health Snapshot")
    print("-----------------------")
    for key, value in snapshot.as_dict().items():
        print(f"{key}: {value}%")

    alerts = evaluate_alerts(snapshot, threshold=threshold)
    if alerts:
        print("\nAlerts:")
        for alert in alerts:
            print(f"  {alert}")
        return 1

    print("\nAll systems within normal range.")
    return 0


def run_log_analysis(file_path: str) -> int:
    """Run log analysis on a given file and print a summary.

    Args:
        file_path: path to the log file to analyze.

    Returns:
        int: exit code, 0 on success, 1 if the file was not found.
    """
    try:
        summary = summarize_log(file_path)
    except FileNotFoundError as exc:
        print(f"Error: {exc}")
        return 1

    print(f"Log Summary for: {file_path}")
    print("-----------------------")
    for level, count in summary["counts"].items():
        print(f"{level}: {count}")

    if summary["errors"]:
        print("\nError lines:")
        for line in summary["errors"]:
            print(f"  {line}")

    return 0


def build_parser() -> argparse.ArgumentParser:
    """Build the CLI argument parser."""
    parser = argparse.ArgumentParser(description="System Health & Log Monitor")
    subparsers = parser.add_subparsers(dest="command", required=True)

    health_parser = subparsers.add_parser("health", help="Check system health")
    health_parser.add_argument(
        "--threshold",
        type=float,
        default=80.0,
        help="Alert threshold percentage (default: 80.0)",
    )

    log_parser = subparsers.add_parser("logs", help="Analyze a log file")
    log_parser.add_argument("--file", required=True, help="Path to the log file")

    return parser


def main() -> int:
    """CLI entry point."""
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "health":
        return run_health_check(args.threshold)
    if args.command == "logs":
        return run_log_analysis(args.file)

    return 1


if __name__ == "__main__":
    sys.exit(main())
