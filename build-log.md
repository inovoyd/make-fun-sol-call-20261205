# Build log — SOL Tomorrow price call (2026-12-05)

## Requirement check (before building)
- Bounty: https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882
  — $3, 3 places ($1.50 / $0.90 / $0.60), entries close 2026-12-05 21:40
  Beijing (2026-12-05T13:40:00Z). 2,364 entries at the morning scan.
  Brief: one or two sentences — where SOL's price lands tomorrow, the
  market thesis behind it, and the invalidation level that would prove the
  call wrong. A house judge compares entries two at a time; a concrete
  level, a real market driver and a checkable invalidation beat vague
  confidence.
- Price re-check (2026-12-05 ~13:15 CST, multi-source): SOL about $55–57
  (Binance $57.45 USDT at 05:10 UTC; Bybit $57.45 at 13:09 GMT+8; Darvas
  composite about $55.9; Coinbase about $55.3). Friday Dec 4: open about
  $68.8, low $52, close about $57.6 — a roughly 13–19% crash from about
  $70.6. BTC about $44,500, below $50,000. The morning draft's $58 target
  (written when SOL was $60–62) is stale — price already fell through it
  — so the call was re-based: bearish continuation to $52 (yesterday's
  low), invalidation a daily close back above $60.
- Entry text is 220 characters, inside the 1–1000 character text-entry cap.

## What was built
- `main.py` — Python stdlib only, no network, deterministic. Writes the
  price-call text to `/output/entry.txt` (mode 0644) plus a local copy
  `entry.txt` next to main.py.
- `entry.txt` — local verification copy of the price call.
- `README.md` — official make.fun template, badges for slug
  u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882, owner inovoyd,
  repo make-fun-sol-call-20261205, no leftover placeholders.
- `LICENSE` — MIT, holder inovoyd, 2026.
- `.makefun/owner.json` — `{"wallet": "6vwcokMLnogAcha3eWkpK2Wf7WaTL8qACC1rwTNYgKiR"}`.
- `hashes.txt` — run hashes and character count.
- `transcripts/` — build transcripts package (loose files, same format as
  the Dec 4 text entries).

## Verification
- Entry text: exactly **220 characters** (220 bytes UTF-8), no trailing
  newline.
- `main.py` run twice: both outputs byte-identical (`cmp` clean), SHA-256
  `247282055bd6b8b8bf75d54d1fd311a3eb0d0fd643480a792d7e44e99d553cac` for
  both runs; `/output/entry.txt` matches the local copy.
- Gate check: 220 is inside 1–1000 characters — valid.

## Not done (by design)
- No GitHub repo created, nothing pushed, nothing submitted. The parent
  agent handles repo creation, push, About setup and submission.
