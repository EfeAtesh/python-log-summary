import argparse
from collections import Counter
from pathlib import Path
from typing import Iterable

LEVELS = ("INFO", "WARN", "ERROR")

def main(log_file: Path, levels: Iterable[str]) -> None:
    """Summarize the log file by counting the occurrences of each log level."""
    if not log_file.exists():
        print(f"Log file {log_file} does not exist.")
        return

    with log_file.open(encoding="utf-8") as f:
        lines = f.readlines()

    level_counts = Counter()
    for line in lines:
        parts = line.split(" - ")
        if parts and parts[0] in levels:
            level_counts[parts[0]] += 1

    print("Log Level Summary:")
    for level in levels:
        print(f"{level}: {level_counts[level]}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Summarize log file by log levels.")
    parser.add_argument("log_file", type=Path, help="Path to the log file.")
    parser.add_argument(
        "--levels",
        nargs="+",
        default=LEVELS,
        help=f"Log levels to summarize (default: {LEVELS}).",
    )
    args = parser.parse_args()

    main(args.log_file, args.levels)

    