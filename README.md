# SYNTH DISTRICT — site

Public showcase and shop front for **SYNTH DISTRICT**, a Korean-cyberpunk wallpaper studio.
Static site, served by GitHub Pages from `main` / root:
<https://mungcreative.github.io/synth-district/>

## What is here

```
index.html          the whole site (HTML + CSS + i18n dictionary + lightbox + GA4)
404.html            dark "wrong district" page
assets/img/         web-optimised artwork (hero, 5 works × 3 formats, free Vol.0, NEXUS teasers)
assets/img/works/   per-work desktop 16:9 (1600w), phone 9:16 (900w), ultrawide 21:9 (1600w)
tools/prep_assets.py  regenerates assets/img from the master artwork outside the repo
```

## Product links

| Item | Payhip ID | Price |
| --- | --- | --- |
| 01 Rainy Neon Seoul | `40iGy` | $3.00 (regular $4.99) |
| 02 Neon Harbor Busan | `zEkxg` | $3.00 |
| 03 Neo Hanok District | `3AQVt` | $3.00 |
| 04 Neon Underground Seoul | `prbXA` | $3.00 |
| 05 Cyber Jeju | `h3wdm` | $3.00 |
| KOREAN CYBERPUNK COLLECTION VOL.1 | `EwDm2` | $14.99 (regular $16.99) |
| Free Wallpaper Vol.0 | `hIOpe` | $0 |

Every outbound product link carries `?utm_source=synthdistrict_site&utm_medium=referral`.

## Editing

- Copy lives in `SD_I18N` inside `index.html`. Six languages: `en` (default), `ko`, `ja`, `zh`, `es`, `fr`.
  Every language must carry the same key set; the markup uses `data-i18n` / `data-i18n-aria`.
- Adding a work: add images under `assets/img/works/`, add an entry to `WORKS` (product ID + three paths),
  and add a card in the collection grid.
- `buy_click` (GA4 `G-MM97B1J0D6`) is mapped by Payhip product ID in the `PRODUCTS` table at the bottom.

## Notes

- Artwork is original and AI-assisted; Korean neon signs are corrected by hand.
- All artwork is sold under a personal-use license.
