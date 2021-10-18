from __future__ import annotations

from dataclasses import asdict
from datetime import datetime
from pathlib import Path
from typing import Iterable, List

from .model import TimeEntry


DATE_FORMAT = "%Y-%m-%dT%H:%M:%S"


class FileStorage:
    """
    Very small file based storage for time entries.

    Data is stored as one JSON line per entry. This is easy
    to inspect and can be processed by other tools later.
    """

    def __init__(self, path: Path) -> None:
        self.path = path

    def load(self) -> List[TimeEntry]:
        if not self.path.exists():
            return []

        entries: List[TimeEntry] = []
        for raw in self.path.read_text().splitlines():
            raw = raw.strip()
            if not raw:
                continue
            data = self._parse_line(raw)
            entries.append(data)
        return entries

    def append(self, entries: Iterable[TimeEntry]) -> None:
        lines = [self._format_entry(entry) for entry in entries]
        text = "\n".join(lines) + "\n"
        if self.path.exists():
            with self.path.open("a", encoding="utf8") as f:
                f.write(text)
        else:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            self.path.write_text(text, encoding="utf8")

    def _format_entry(self, entry: TimeEntry) -> str:
        payload = asdict(entry)
        payload["start"] = entry.start.strftime(DATE_FORMAT)
        if entry.end is not None:
            payload["end"] = entry.end.strftime(DATE_FORMAT)
        return repr(payload)

    def _parse_line(self, raw: str) -> TimeEntry:
        # Using literal_eval keeps dependencies minimal.
        from ast import literal_eval

        payload = literal_eval(raw)
        payload["start"] = datetime.strptime(payload["start"], DATE_FORMAT)
        if payload.get("end"):
            payload["end"] = datetime.strptime(payload["end"], DATE_FORMAT)
        return TimeEntry(**payload)

