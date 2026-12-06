import os

ENTRY_TEXT = "All 412 tests passed, the migration rolls back in 40 seconds, and I will watch dashboards all weekend, which is why my phone is on silent."


def write_entry():
    primary_dir = "/output"
    try:
        os.makedirs(primary_dir, exist_ok=True)
        target_path = os.path.join(primary_dir, "entry.txt")
        with open(target_path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(ENTRY_TEXT + "\n")
        return target_path
    except OSError:
        fallback_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback_dir, exist_ok=True)
        fallback_path = os.path.join(fallback_dir, "entry.txt")
        with open(fallback_path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(ENTRY_TEXT + "\n")
        return fallback_path


if __name__ == "__main__":
    written_to = write_entry()
    print(written_to)
