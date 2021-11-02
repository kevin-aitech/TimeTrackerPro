from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path


@dataclass
class Settings:
    data_dir: Path


def load_settings() -> Settings:
    root = os.getenv("TIMETRACKERPRO_HOME")
    if root:
        base = Path(root).expanduser()
    else:
        base = Path.home() / ".timetrackerpro"
    return Settings(data_dir=base)

