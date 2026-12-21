"""One-line snooze excuse entry."""

import os

ENTRY = "Five more minutes, alarm: I fell asleep 12 minutes ago, so this is legally still bedtime, not a wake-up call."


def main():
    out_dir = os.environ.get("ENTRY_OUT", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
