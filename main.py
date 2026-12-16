"""Entry for The Funniest 2030 Prediction in One Line.

Writes one wholesome, realistic one-line prediction about 2030 to
/output/entry.txt, as the competition gate requires.
"""

import os

LINE = (
    "In 2030, Grandma Rosa will tip the drone $2 for delivering her tomato "
    "soup, then wave it inside for tea: 'You flew all this way, sweetheart. Sit.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
