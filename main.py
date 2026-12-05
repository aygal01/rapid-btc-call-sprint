"""Rapid BTC Call Sprint — one-line Bitcoin price call.

Writes the call to /output/entry.txt (the grader's artifact path).
Stdlib only. Deterministic: the same line on every run.
"""

import os

CALL = (
    "Bitcoin retests $40,000 within 48 hours: ETF outflows and a $3.8B "
    "leverage flush leave no bid below the $41,500 flash-crash low."
)

# The gate requires 1-160 UTF-8 characters, one line, not only whitespace.
assert 1 <= len(CALL) <= 160, f"call is {len(CALL)} chars"
assert "\n" not in CALL and CALL.strip() == CALL


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CALL)
    print(CALL)


if __name__ == "__main__":
    main()
