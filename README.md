# TRVLER.co - Happy New Year 2027 email

Email template for beehiiv. Preview: https://raja-sheraz.github.io/new-year-2027/

- Subject: Happy New Year 2027! Wishing You a Year Full of Adventures ✨
- Preview text: May 2027 bring you beautiful journeys, unforgettable memories, new discoveries and countless reasons to explore.

| File | What it is |
|---|---|
| `tools/art.mjs` | Draws the pictures: desktop 670px, phone 400px. Run `node tools/art.mjs d` and `node tools/art.mjs m`. |
| `tools/build.py` | Links and alt words. Writes `index.html`. |
| `make-snippet.py` | Builds the two beehiiv files. |
| `beehiiv-snippet.html` | Paste in the HTML snippet block. |
| `beehiiv-header-css.html` | Paste in Email header > Custom code. |
| `tools/check.mjs`, `tools/check-text-size.cjs` | Checks: widths, no-CSS, dark, large phone text. |

- beehiiv: Width field 560 (the header CSS makes it 670), margin 0, padding 0, Keep colors Yes, Read online off, audience Email only.
- A changed image always gets a new file name. After sending, never delete or rename anything in `img/`.
