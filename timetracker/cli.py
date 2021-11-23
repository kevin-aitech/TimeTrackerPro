import argparse
from datetime import datetime, timedelta
from typing import List

from .model import TimeEntry
from .config import load_settings
from .storage import FileStorage
from .reporting import daily_totals
from .export import export_csv


def _default_storage() -> FileStorage:
    settings = load_settings()
    return FileStorage(settings.data_dir / "entries.log")


def cmd_log(args: argparse.Namespace) -> None:
    storage = _default_storage()
    now = datetime.now()
    if args.duration:
        try:
            seconds = int(float(args.duration) * 60 * 60)
        except ValueError:
            raise SystemExit("Duration must be a number of hours, e.g. 1.5")
        start = now - timedelta(seconds=seconds)
    else:
        start = now

    entry = TimeEntry(
        task=args.task,
        start=start,
        end=now,
        notes=args.note or "",
    )
    storage.append([entry])
    print(f"Logged {args.task!r} at {now.isoformat(timespec='seconds')}")


def cmd_list(_: argparse.Namespace) -> None:
    storage = _default_storage()
    entries: List[TimeEntry] = storage.load()
    if not entries:
        print("No entries recorded yet.")
        return

    for entry in entries:
        duration = entry.duration_seconds or 0
        print(
            f"{entry.start.isoformat(timespec='seconds')} | "
            f"{duration:6d}s | "
            f"{entry.task}"
        )


def cmd_summary(_: argparse.Namespace) -> None:
    storage = _default_storage()
    entries: List[TimeEntry] = storage.load()
    if not entries:
        print("No entries recorded yet.")
        return

    print("Daily totals:")
    for day, seconds in daily_totals(entries):
        hours = seconds / 3600.0
        print(f"{day.isoformat()}  {hours:5.2f}h")


def cmd_export(args: argparse.Namespace) -> None:
    storage = _default_storage()
    entries: List[TimeEntry] = storage.load()
    if not entries:
        print("No entries recorded yet.")
        return

    target = args.path
    export_csv(entries, Path(target))
    print(f"Wrote {len(entries)} entries to {target}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="timetracker",
        description="Small CLI to log time entries.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    log_parser = sub.add_parser("log", help="Log a finished time entry.")
    log_parser.add_argument("task", help="Short description of the task.")
    log_parser.add_argument(
        "-d",
        "--duration",
        help="Duration in hours (e.g. 1.5). If omitted, the entry is instantaneous.",
    )
    log_parser.add_argument("-n", "--note", help="Optional note for this entry.")
    log_parser.set_defaults(func=cmd_log)

    list_parser = sub.add_parser("list", help="List recorded entries.")
    list_parser.set_defaults(func=cmd_list)

    summary_parser = sub.add_parser("summary", help="Show daily totals.")
    summary_parser.set_defaults(func=cmd_summary)

    export_parser = sub.add_parser("export", help="Export entries to CSV.")
    export_parser.add_argument("path", help="Destination CSV file.")
    export_parser.set_defaults(func=cmd_export)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    func = getattr(args, "func", None)
    if func is None:
        parser.print_help()
        return 1
    func(args)
    return 0
