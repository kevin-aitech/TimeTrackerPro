from __future__ import annotations

import csv
from pathlib import Path
from typing import Iterable

from .model import TimeEntry


def export_csv(entries: Iterable[TimeEntry], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf8") as f:
        writer = csv.writer(f)
        writer.writerow(["start", "end", "seconds", "task", "notes"])
        for entry in entries:
            seconds = entry.duration_seconds or 0
            writer.writerow(
                [
                    entry.start.isoformat(timespec="seconds"),
                    entry.end.isoformat(timespec="seconds") if entry.end else "",
                    seconds,
                    entry.task,
                    entry.notes,
                ]
            )

