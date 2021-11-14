from datetime import datetime, timedelta

from timetracker.model import TimeEntry


def test_duration_for_closed_entry():
    start = datetime(2021, 10, 18, 20, 15, 0)
    end = start + timedelta(hours=1, minutes=30)
    entry = TimeEntry(task="test", start=start, end=end)

    assert entry.duration_seconds == 90 * 60


def test_duration_for_open_entry_is_none():
    start = datetime(2021, 10, 18, 20, 15, 0)
    entry = TimeEntry(task="test", start=start)

    assert entry.duration_seconds is None

