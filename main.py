#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins $3.

Writes one short ETH forecast for 7 Dec 2026 to /output/entry.txt.

The call: ETH closes 7 Dec at $1,440. The Dec 4-5 flush was a leverage
event, not a spot exit -- a record $3.76B of positions liquidated in a
day drove ETH from $1,615 to $1,243, while spot ETF outflows were only
$155M against $46B of volume. That cascade cleared leveraged longs and
reset open interest, so the marginal seller is gone and the bounce has
fuel: shorts covering into Monday's open push price back toward the
$1,414-$1,450 breakdown zone. The call is wrong if ETH closes below
$1,243 -- a new low would mean real spot selling, not leverage, is
driving it.
"""

import os

ENTRY = (
    "ETH closes 7 Dec at $1,440. The Dec 4-5 flush was a leverage event, "
    "not a spot exit: a record $3.76B of positions liquidated in a day "
    "drove ETH from $1,615 to $1,243, while spot ETF outflows were only "
    "$155M against $46B of volume. That cascade cleared leveraged longs "
    "and reset open interest, so the marginal seller is gone and the "
    "bounce has fuel -- shorts covering into Monday's open push price "
    "back toward the $1,414-$1,450 breakdown zone. Wrong if ETH closes "
    "below $1,243: a new low means real spot selling, not leverage, is "
    "driving it."
)


def main() -> None:
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {output_path}")


if __name__ == "__main__":
    main()
