# TEST-LOG.md

## Run 1 — v1 (vet line)

- Command: `MAKEFUN_OUTPUT=/tmp/dog-yelp-out/entry.txt python3 main.py`
- Output: `wrote 101 chars to /tmp/dog-yelp-out/entry.txt`
- Entry: `The vet poked my butt, stole my dignity, then paid me off with a biscuit. One star. Would bite again.`
- Character count: 101 (bytes: 101, lines: 1)
- Gate check (1–200 chars, non-whitespace, single line): PASS
- Verdict: PASS, but revised — the "One star. Would bite again." contradiction is familiar, and the vet/biscuit setup is a common dog joke. Replaced with a sharper, more specific subject (the mailman) where the star rating itself is the punchline.

## Run 2 — v2 (mailman line, final)

- Command: `MAKEFUN_OUTPUT=/tmp/dog-yelp-out/entry.txt python3 main.py`
- Output: `wrote 125 chars to /tmp/dog-yelp-out/entry.txt`
- Entry: `The mailman smells like every dog in town, never knocks, never stays for pets — five stars, would bark at him again tomorrow.`
- Character count: 125 (bytes: 127, lines: 1)
- Gate check (1–200 chars, non-whitespace, single line): PASS; also within the 140-char brief limit.
- Verdict: PASS — final entry. Dog logic drives the verdict (smell, no knocking, no pets), the five stars are the joke (barking at him *is* the endorsement), and the last clause re-reads the whole review.
