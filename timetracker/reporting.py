from collections import defaultdict
from datetime import date
from typing import Dict, Iterable, List, Tuple

from .model import TimeEntry


def group_by_day(entries: Iterable[TimeEntry]) -> Dict[date, List[TimeEntry]]:
    grouped: Dict[date, List[TimeEntry]] = defaultdict(list)
    for entry in entries:
        grouped[entry.start.date()].append(entry)
    return dict(grouped)


def daily_totals(entries: Iterable[TimeEntry]) -> List[Tuple[date, int]]:
    totals: Dict[date, int] = defaultdict(int)
    for entry in entries:
        duration = entry.duration_seconds or 0
        totals[entry.start.date()] += duration
    return sorted(totals.items(), key=lambda item: item[0])

