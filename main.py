#!/usr/bin/env python3
"""SOL Tomorrow: $52 — deterministic entry writer.

Writes a one-to-two-sentence Solana price call for tomorrow (target $52,
thesis, invalidation) as plain text to /output/entry.txt, plus a local
copy entry.txt next to this file for verification.

Stdlib only, no network, fully deterministic: the same text every run.
"""

import os

TEXT = "SOL lands at $52 tomorrow. Friday's crash broke $60 support on heavy volume as BTC lost $50,000, and with no bid yet stepping in, yesterday's $52 low is the next magnet; a daily close back above $60 invalidates the call."

OUTPUT_PATH = "/output/entry.txt"


def main():
    data = TEXT.encode("utf-8")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    os.chmod(OUTPUT_PATH, 0o644)
    local_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    with open(local_path, "wb") as f:
        f.write(data)
    os.chmod(local_path, 0o644)
    print(f"Wrote {len(TEXT)} characters ({len(data)} bytes) to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
