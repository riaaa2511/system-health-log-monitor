"""System health monitoring utilities.

Provides functions to check CPU, memory, and disk usage, and to
evaluate whether any of them breach a configurable alert threshold.
"""

from dataclasses import dataclass

import psutil


@dataclass
class HealthSnapshot:
    """A single point-in-time snapshot of system health metrics."""

    cpu_percent: float
    memory_percent: float
    disk_percent: float

    def as_dict(self) -> dict:
        """Return the snapshot as a plain dictionary."""
        return {
            "cpu_percent": self.cpu_percent,
            "memory_percent": self.memory_percent,
            "disk_percent": self.disk_percent,
        }


def get_health_snapshot() -> HealthSnapshot:
    """Collect current CPU, memory, and disk usage percentages.

    Returns:
        HealthSnapshot: current system health metrics.
    """
    cpu_percent = psutil.cpu_percent(interval=0.1)
    memory_percent = psutil.virtual_memory().percent
    disk_percent = psutil.disk_usage("/").percent
    return HealthSnapshot(cpu_percent, memory_percent, disk_percent)


def evaluate_alerts(snapshot: HealthSnapshot, threshold: float = 80.0) -> list:
    """Compare a health snapshot against a threshold and list breaches.

    Args:
        snapshot: the HealthSnapshot to evaluate.
        threshold: percentage above which a metric is considered critical.

    Returns:
        list[str]: human-readable alert messages, empty if all metrics
        are within the threshold.
    """
    alerts = []
    checks = {
        "CPU": snapshot.cpu_percent,
        "Memory": snapshot.memory_percent,
        "Disk": snapshot.disk_percent,
    }
    for name, value in checks.items():
        if value >= threshold:
            alerts.append(f"ALERT: {name} usage at {value}% (threshold {threshold}%)")
    return alerts
