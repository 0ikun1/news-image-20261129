[![news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/c/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/0ikun1/news-image-20261129/rank.svg)](https://make.fun/c/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/0ikun1/news-image-20261129/reward.svg)](https://make.fun/c/news-image-20261129)

# The World in One Day — 29 November 2026

One image summing up the world's news of Sunday, 29 November 2026, for the
[make.fun](https://make.fun/c/news-image-20261129) news-image competition.

Lead story: Spain's snap election — Socialist PM Pedro Sánchez concedes after
eight years in power as the conservative People's Party wins. Also covered:
the international stabilisation force approved for Gaza, the magnitude 5.0
earthquake off Los Angeles, Taiwan's local elections, Pakistan's troop
deployment to Saudi Arabia, and Rodrigo Duterte's ICC trial — plus the day's
other headlines in the footnotes strip.

## How it is built

`entry.png` (1024×1024, rendered with Pillow from the headlines) is the
image. `main.py` is the entrypoint: standard library only, no network — it
copies `entry.png` to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR`).

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see `LICENSE`.
