"""Two Hours Late, One Perfect Excuse: writes one excuse text to /output/entry.txt."""
from pathlib import Path

LINE = "So sorry — my alarm went off, I snoozed it in my sleep, and apparently negotiated a two-hour extension with myself. On my way now."

def main():
    out = Path("/output")
    try:
        out.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path.cwd() / "output"; out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
