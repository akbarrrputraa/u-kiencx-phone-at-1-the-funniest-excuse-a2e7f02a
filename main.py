"""Phone at 1%: The Funniest Excuse.

Writes one funny line, in the dying phone's own voice, to
/output/entry.txt for the make.fun judge.
"""

import os

EXCUSE = (
    "At 20% I warned you, at 10% I begged, at 5% I made peace. "
    "At 1%? Tell my charger she was the only one who ever gave me energy."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
