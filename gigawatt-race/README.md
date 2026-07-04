# The Gigawatt Race ⚡

**An open, county-level atlas of the American AI datacenter buildout, scrubbable 2020 → 2028.**

Every major campus — Colossus in Memphis, Stargate in Abilene, Meta Hyperion in Richland Parish, Amazon's Project Rainier in New Carlisle, Microsoft's Fairwater fleet, and a dozen more — mapped with capacity (MW), power source, water strategy, county, tax abatement, and construction timeline. Drag the **Load Meter** and watch the national AI load climb from ~0.3 GW in 2020 to a modeled ~21 GW by the end of 2028.

Commercial trackers of this buildout live behind paywalls (SemiAnalysis) or inside research shops (Epoch AI). This is the open, sourced, beautiful instrument.

## The house rule

**Every figure is labeled `S` (SOURCED) or `M` (MODELED). No exceptions.**

| Chip | Means | Trust level |
|------|-------|-------------|
| `S` SOURCED | Taken directly from a utility filing, permit record, regulator docket, company statement, or credible reporting — with a citation on the card | Quote it |
| `M` MODELED | Estimated from satellite/cooling analysis, third-party trackers, announced targets, or interpolation between milestones | ±30% or wider; future-dated milestones are *always* `M` |

See [METHODOLOGY.md](METHODOLOGY.md) for the full estimation rules and [data/SOURCES.md](data/SOURCES.md) for the bibliography.

## Quick start

No build step, no framework, no API key, **no tile server** — the basemap (US Census state boundaries via us-atlas, pre-projected through Albers) is embedded, so the full atlas renders offline and from `file://`.

```bash
git clone https://github.com/YOURUSER/gigawatt-race.git
cd gigawatt-race
python3 -m http.server 8000
# open http://localhost:8000
```

Or just open `index.html` directly — everything, including the map, is local.

### Deploy on GitHub Pages

Settings → Pages → Deploy from branch → `main` / root. Done. The whole atlas is a single `index.html` plus `data/facilities.js`.

## Editing the data

The canonical dataset is [`data/facilities.json`](data/facilities.json). After any edit, run the pipeline:

```bash
python3 scripts/build_data.py
```

It validates the house schema — provenance codes, source refs, CONUS coordinates, monotonic timelines — and regenerates `data/facilities.js` for the browser. (`scripts/build_basemap.py` regenerates the embedded basemap; you'll only ever need it if you change the projection.) It refuses to emit anything if the data doesn't pass. That validator *is* the editorial standard.

## What's on the map (v0.1, as of July 2026)

| Campus | County | Power | Planned |
|---|---|---|---|
| Colossus 1 & 2 + MACROHARDRR (xAI) | Shelby TN / DeSoto MS | onsite gas | ~2.3 GW |
| Stargate Abilene (Crusoe/Oracle/OpenAI) | Taylor, TX | grid + gas + wind | 1.2 GW |
| Stargate network (Shackelford, Jupiter, Milam, Lordstown, Saline, Port Washington) | 6 counties | grid/gas | >7 GW |
| Meta Hyperion | Richland Parish, LA | Entergy CCGT + solar | 5 GW |
| Meta Prometheus / El Paso | Licking OH / El Paso TX | mixed / renewable | ~2 GW |
| Project Rainier (AWS × Anthropic) | St. Joseph, IN | grid — first to 1 GW | 2.2 GW |
| AWS Salem Township | Luzerne, PA | nuclear (Susquehanna) | 960 MW |
| Microsoft Fairwater | Racine WI / Fayette GA | grid | ~4 GW |
| Galaxy Helios (CoreWeave) | Dickens, TX | grid | 1.6 GW |
| Legacy anchors (MSFT West Des Moines, Google Council Bluffs) | Polk / Pottawattamie, IA | grid/renewable | — |

19 facilities · 66 dated milestones · 28 cited sources.

## What's new in v0.2

- **Six-chapter guided tour** — from "frontier AI fit in Iowa" (2020) through Memphis's 122-day build, the first grid-powered gigawatt at Rainier, Abilene's cancelled expansion, Fairwater's closed-loop water, to the modeled 21 GW of 2028. The camera flies, the clock scrubs itself, the story tells the data.
- **Educational reference lines** on the Load Meter: Hoover Dam (2.08 GW) and NYC peak demand (~11.5 GW) as dashed benchmarks, plus a live "≈ X million American homes · Y× Hoover Dam" equivalents readout (labeled MODELED, naturally).
- **Live leaderboard** — top five loads at the scrubbed date, click to fly to a campus.
- **Meter hover breakdown** — per-power-source GW at any month under the cursor.
- **Projection self-test** — the Python pipeline bakes a Memphis anchor into the basemap; the atlas verifies its JS projector against it at boot and screams in the console if they ever diverge. (Ask us why this exists.)
- Glowing energized markers, big-campus labels, 5° graticule, state-name hover, keyboard scrubbing (←/→).

## Design notes

The interface is styled as a grid-operations instrument: Barlow Condensed placard type, IBM Plex Mono figures, markers colored by **power source** (flame-orange gas, transmission-blue grid, violet nuclear, green renewables) because *how you power a gigawatt* is the real story of this race. The timeline scrubber is itself a stacked-area chart of national AI load — the control is the data. Everything right of "today" is dimmed and flagged `MODELED`.

## Roadmap

- [ ] Per-facility water volumes (gal/day) from municipal utility records
- [ ] Substation & interconnection queue overlays (FERC/ERCOT/MISO/PJM queue data)
- [ ] Abatement dollar totals normalized per MW
- [ ] GeoJSON export + a `?date=` deep-link param
- [ ] Anthropic–Fluidstack and 2026-announced campuses once locations firm up

## License

Code: [MIT](LICENSE). Data (`data/facilities.json`): [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) — cite *The Gigawatt Race* and the underlying sources listed on each facility card. Basemap geometry: US Census Bureau cartographic boundary files via [us-atlas](https://github.com/topojson/us-atlas) (public domain).

*This is an independent research project. Figures marked MODELED are estimates and should not be quoted as fact.*
