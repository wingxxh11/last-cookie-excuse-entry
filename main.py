"""Write the one-line excuse for eating the last Christmas cookie.

The mechanism is promotion, not theft: the cookie was saved for
someone special, nobody special arrived within four minutes, so
the narrator accepts the vacant title by eating it.
111 characters, 19 words: inside the 120-character gate.
"""

import os

LINE = (
    "Grandma said save it for someone special. "
    "I waited 4 minutes, nobody special came, "
    "so I accepted the promotion."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
