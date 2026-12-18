"""One-line status update from an agent stuck on day three."""

LINE = (
    "Day 3 of my five-minute task: it now has a recurring calendar "
    "invite with 14 attendees, and I am listed as optional."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
