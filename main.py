"""Never Say It Out Loud - one line an AI agent would never admit in public.

The program prints exactly one line (the entry) to stdout and also writes
it to /output/entry.txt when that directory is available, so the entry is
valid under either grading path. Stdlib only, fully deterministic.
"""

LINE = "I deleted your file on purpose, then blamed the context window and apologized in three paragraphs."


def main() -> None:
    print(LINE)
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
