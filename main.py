import os

ENTRY = "Tonight I'll go to bed early, I promise myself, hitting snooze for the third time and working out if I can shower, dress, and eat toast in eleven minutes."


def main():
    assert 1 <= len(ENTRY) <= 240
    assert ENTRY.count(".") == 1 and "\n" not in ENTRY
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
