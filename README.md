TimeTrackerPro
==============

TimeTrackerPro is a small personal side project to experiment with building a simple time tracking tool that fits into a command‑line driven workflow.

The idea is to have:
- A lightweight command line interface to log work sessions
- Basic reporting for daily summaries
- Plain text storage so it is easy to inspect and back up

This project is intentionally minimal and is mostly a playground for iterating on a realistic solo workflow:
- Start with a small core feature set
- Evolve the data model as new needs appear
- Add scripts and utilities over time

The code is written in Python and aims to stay dependency‑light. It intentionally avoids any external services.

Planned features
----------------
- Add a small wrapper script for common commands
- Optional tags for grouping tasks

Usage
-----

Examples assume the package is available on your `PYTHONPATH`:

- Log an instantaneous entry:

  `python -m timetracker log "read docs"`

- Log a 1.5 hour session:

  `python -m timetracker log "feature work" -d 1.5`

- See a plain list of entries:

  `python -m timetracker list`

- Show a daily summary:

  `python -m timetracker summary`

- Export all entries to CSV:

  `python -m timetracker export ./out.csv`

