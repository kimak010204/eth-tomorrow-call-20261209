"""ETH Tomorrow: Sharpest Price Call Wins.

Writes one sharp ETH call for the next trading day to /output/entry.txt:
a direction, one checkable catalyst, and one exact invalidation price.
No network, stdlib only, deterministic output.

Grounding (checked live 9 Dec 2026 ~07:10 WIB): ETH ~$1,433
(CoinGlass $1,432.9, Finnhub $1,430.17 at 00:01 UTC); 24h high $1,467.20
is the invalidation level. Catalyst: FOMC decision 9 Dec 2pm ET, 25bp hike
fully priced (~94-98% per CME FedWatch/Polymarket), 2027 dots the mover
(Natixis: median 4.6% implies two more hikes).
"""

import os

ENTRY = (
    "ETH falls tomorrow: the Fed hikes 25bp at 2pm ET and the 2027 dots "
    "point to two more hikes. Wrong if ETH trades above $1,467."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
