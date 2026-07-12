"""Unit tests for the system_monitor module."""

from src.system_monitor import HealthSnapshot, evaluate_alerts


def test_health_snapshot_as_dict():
    """HealthSnapshot.as_dict returns the expected keys and values."""
    snapshot = HealthSnapshot(cpu_percent=50.0, memory_percent=60.0, disk_percent=70.0)
    result = snapshot.as_dict()
    assert result == {
        "cpu_percent": 50.0,
        "memory_percent": 60.0,
        "disk_percent": 70.0,
    }


def test_evaluate_alerts_no_breach():
    """No alerts are returned when all metrics are below the threshold."""
    snapshot = HealthSnapshot(cpu_percent=10.0, memory_percent=20.0, disk_percent=30.0)
    alerts = evaluate_alerts(snapshot, threshold=80.0)
    assert alerts == []


def test_evaluate_alerts_single_breach():
    """An alert is returned for the metric that breaches the threshold."""
    snapshot = HealthSnapshot(cpu_percent=95.0, memory_percent=20.0, disk_percent=30.0)
    alerts = evaluate_alerts(snapshot, threshold=80.0)
    assert len(alerts) == 1
    assert "CPU" in alerts[0]


def test_evaluate_alerts_multiple_breaches():
    """Alerts are returned for every metric that breaches the threshold."""
    snapshot = HealthSnapshot(cpu_percent=95.0, memory_percent=90.0, disk_percent=30.0)
    alerts = evaluate_alerts(snapshot, threshold=80.0)
    assert len(alerts) == 2
