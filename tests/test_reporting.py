from datetime import datetime

from timetracker.model import TimeEntry
from timetracker.reporting import daily_totals


def test_daily_totals_groups_by_date():
    entries = [
        TimeEntry(
            task="a",
            start=datetime(2021, 10, 18, 9, 0, 0),
            end=datetime(2021, 10, 18, 10, 0, 0),
        ),
        TimeEntry(
            task="b",
            start=datetime(2021, 10, 18, 11, 0, 0),
            end=datetime(2021, 10, 18, 12, 30, 0),
        ),
        TimeEntry(
            task="c",
            start=datetime(2021, 10, 19, 9, 0, 0),
            end=datetime(2021, 10, 19, 10, 0, 0),
        ),
    ]

    totals = daily_totals(entries)
    days = [d for d, _ in totals]
    seconds = [s for _, s in totals]

    assert len(totals) == 2
    assert days[0].isoformat() == "2021-10-18"
    assert days[1].isoformat() == "2021-10-19"
    # 1h + 1.5h = 2.5h
    assert seconds[0] == int(2.5 * 3600)
    assert seconds[1] == 3600

