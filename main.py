"""Two Hours Late, One Perfect Excuse: writes one excuse text to /output/entry.txt."""
from pathlib import Path

LINE = "Sorry I'm two hours late — my alarm rang, I negotiated a snooze in my sleep, and somehow signed myself a two-hour extension. Coffee's on me."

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
