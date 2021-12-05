from datetime import datetime
from pathlib import Path

from timetracker.model import TimeEntry
from timetracker.storage import FileStorage


def test_roundtrip_preserves_core_fields(tmp_path: Path):
    storage = FileStorage(tmp_path / "entries.log")
    entry = TimeEntry(
        task="roundtrip",
        start=datetime(2021, 10, 18, 21, 0, 0),
        end=datetime(2021, 10, 18, 22, 0, 0),
        notes="something",
    )

    storage.append([entry])
    loaded = storage.load()

    assert len(loaded) == 1
    loaded_entry = loaded[0]
    assert loaded_entry.task == entry.task
    assert loaded_entry.start == entry.start
    assert loaded_entry.end == entry.end
    assert loaded_entry.notes == entry.notes

