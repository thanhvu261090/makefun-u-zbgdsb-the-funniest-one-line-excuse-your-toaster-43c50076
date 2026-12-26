"""Write the one-line toaster excuse entry (stdlib only, deterministic)."""

import os

ENTRY = "I burned it black because you only empty my crumb tray when it smokes, so this morning I made sure you'd notice."


def main():
    assert "\n" not in ENTRY
    assert len(ENTRY) <= 160, len(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
