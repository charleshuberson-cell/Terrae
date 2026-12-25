# World of Terrae

Interactive atlas and wiki of the homebrew 5e world of Terrae.

- `index.html` — the site (maps, wiki pages, search)
- `data.js` — all the content: continents, regions, places, planes, regional maps
- `maps/` — world, continent and regional maps

Published with GitHub Pages.

## History and French version
- `history.js`: the five ages and their events, in English and French.
- `fr-data.js`: French texts for `data.js`, in the same order as the English lists.
- `fr-atlas-hyperios.js`: French text of `atlas-hyperios.js`.
- Anything missing in French on region pages falls back to English. When a place is added or moved in `data.js` or `atlas-hyperios.js`, make the same change in the French file.
- Direct links: `/?lang=fr` or `/?lang=en`.

## Players section
- `players.js`: races and classes, English and French. Lore only, no stats. An entry without `id`, or a subclass in `rest`, would show only its name and link to the book.
- `BOOK_URL` in `index.html` is the page where the Player Handbook is sold.
- `art/`: illustrations (`-s` files are the thumbnails; `sub-fighter-9.webp` is the tenth subclass of the fighter, in the order of `players.js`, whose fifth value is the picture size).
- `equipment.js`: the Equipment chapter of the Player Handbook (p. 294-306), English and French. Links: `#equip-weapons`, `#equip-weapons~longsword`.
- `fr-places.js`: French meaning of the place names. The maps are printed in English, so the English name stays first.

## Rules section
- `rules.js`: spells, conditions, combat and spellcasting from the SRD 5.1 (CC BY 4.0), adapted to Terrae: plane names, dark elves, the Utilize action, the races in the Reincarnate table. French texts are in `fr-rules.js`: the official French SRD 5.1 (CC BY 4.0), with the same adaptations.
- `book` in `rules.js` lists the spells printed only in the Player Handbook (name, page).
- Links: `#rules`, `#spells`, `#spells~wizard`, `#spell-fireball`, `#conditions`, `#cond-prone`, `#combat`, `#spellcasting`.
- The SRD notice at the bottom of these pages must stay.
