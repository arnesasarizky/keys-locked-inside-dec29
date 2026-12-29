"""Write the keys' one-sentence excuse to /output/entry.txt.

The keys are resentful, not sorry: the spare gets the glory, they get
every ordinary Tuesday, so tonight they manufacture the emergency.
"""

import os

SENTENCE = (
    "Sorry, we got tired of the spare key getting praised for emergencies "
    "while we did every Tuesday, so tonight we locked in and became the emergency."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(SENTENCE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
            handle.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
