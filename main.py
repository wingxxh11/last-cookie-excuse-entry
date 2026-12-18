"""Write the one-line excuse for eating the last Christmas cookie.

Revision after round 1: the promotion/vacancy mechanism ranked
1412 of 4055, so this version changes mechanism family entirely.
The cookie is a tenant in the gingerbread house, three weeks
behind on rent, and the narrator is its landlord collecting the
only way a landlord can when the tenant is made of cookie:
rent collection, not theft. The digit anchor is 3 weeks.
109 characters, 22 words: inside the 120-character gate.
"""

import os

LINE = (
    "It owed 3 weeks' rent on the gingerbread house, "
    "so I collected the only way a landlord can: "
    "I ate the tenant."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
