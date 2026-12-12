"""Print a dying laptop's funniest one-line last words."""

import os

ENTRY = (
    "My fan's screaming, my screen's blinking SOS, and you're still "
    "hunting for the charger you're sitting on."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, f"entry must be 1-120 chars, got {len(ENTRY)}"
    assert "\n" not in ENTRY, "entry must be a single line"

    print(ENTRY)

    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass  # best-effort only; stdout is the entry


if __name__ == "__main__":
    main()
