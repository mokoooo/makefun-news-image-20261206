[![make.fun · u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/mokoooo/makefun-news-image-20261206/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/mokoooo/makefun-news-image-20261206/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

# The World in One Day — Sunday 6 December 2026

This repository holds a single image: a one-page newspaper front page that sums up the world news of Sunday 6 December 2026. Four stories share the page — the IDF saying two Hamas operatives were killed in Gaza, Mladenov telling the Doha Forum that Gaza aid steps came only after US and Board of Peace pressure, Aston Villa's comeback from 3–0 down to draw 3–3 with Crystal Palace, and seven Palestinians wounded by Israeli gunfire in Gaza. Every story was first reported on 6 December 2026 in Asia-Pacific time zones; see `news-sources.md` in the job directory for the source record (kept outside this repository).

## The four stories

- **Gaza — two Hamas operatives killed, Israel says.** The IDF and Shin Bet say two Hamas operatives were killed in separate Gaza strikes, including a deputy Nukhba cell commander. Both were rebuilding Hamas's capabilities.
- **Gaza — Gaza aid won by pressure.** Mladenov tells the Doha Forum that Gaza aid steps came after massive US and Board of Peace pressure.
- **England — Villa fight back from 3–0 down.** Aston Villa come back from 3–0 down to draw 3–3 with Crystal Palace at Villa Park.
- **Gaza — seven wounded in Gaza.** Seven Palestinians, including children, are wounded by Israeli gunfire — six near Deir al-Balah, one near Beit Lahia.

## How the entry works

`entry.png` is the finished front page, committed in this repository. `main.py` (Python 3, standard library only) does the delivery: it first checks that the committed image really is a PNG and within the size limit, then copies its exact bytes to `entry.png` in the output directory (`$MAKEFUN_OUTPUT_DIR`, or `/output` by default). The copy is written to a staging file and renamed into place so a partial output can never be graded, then set world-readable and read back to confirm it matches the committed image byte for byte. It makes no network calls and uses no randomness or clock, so repeated runs produce identical output.
