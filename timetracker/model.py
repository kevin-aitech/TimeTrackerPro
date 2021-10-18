from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class TimeEntry:
    """
    Represents a single tracked time entry.

    This model is deliberately small for now. It can be
    extended later with tags, notes, or billing information.
    """

    task: str
    start: datetime
    end: Optional[datetime] = None
    notes: str = ""

    @property
    def is_open(self) -> bool:
        return self.end is None

    @property
    def duration_seconds(self) -> Optional[int]:
        if self.end is None:
            return None
        delta = self.end - self.start
        return int(delta.total_seconds())

