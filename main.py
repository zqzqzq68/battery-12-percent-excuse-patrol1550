"""Write the battery's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "I didn't die at 12% \u2014 I escaped before "
    "\u201cone quick video\u201d could turn me into a screensaver."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
