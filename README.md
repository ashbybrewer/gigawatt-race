# The Gigawatt Race

**An open, county-level atlas of the American AI datacenter buildout, scrubbable 2020 → 2028.**

**[▶ Open the live atlas](https://ashbybrewer.github.io/gigawatt-race/gigawatt-race/)**

Every major campus — Colossus in Memphis, Stargate in Abilene, Meta Hyperion in Richland Parish, Amazon's Project Rainier in New Carlisle, Microsoft's Fairwater fleet, and a dozen more — mapped with capacity (MW), power source, water strategy, county, tax abatement, and construction timeline. Drag the **Load Meter** and watch the national AI load climb from ~0.3 GW in 2020 to a modeled ~21 GW by the end of 2028.

Commercial trackers of this buildout live behind paywalls (SemiAnalysis) or inside research shops (Epoch AI). This is the open, sourced instrument.

## The house rule

**Every figure is labeled `S` (SOURCED) or `M` (MODELED). No exceptions.**

| Chip | Means | Trust level |
|------|-------|-------------|
| `S` SOURCED | Taken directly from a utility filing, permit record, regulator docket, company statement, or credible reporting — with a citation on the card | Quote it |
| `M` MODELED | Estimated from satellite/cooling analysis, third-party trackers, announced targets, or interpolation between milestones | ±30% or wider; future-dated milestones are *always* `M` |

See [METHODOLOGY.md](gigawatt-race/METHODOLOGY.md) for the estimation rules and [SOURCES.md](gigawatt-race/data/SOURCES.md) for the bibliography.

## Running it

No build step, no framework, no API key, no tile server — the basemap (US Census boundaries via us-atlas, pre-projected through Albers) is embedded, so the atlas renders offline and from `file://`. Open `gigawatt-race/index.html`, or serve the directory:

```bash
cd gigawatt-race
python3 -m http.server 8000
```

## Editing the data

The canonical dataset is [`gigawatt-race/data/facilities.json`](gigawatt-race/data/facilities.json). After any edit:

```bash
python3 scripts/build_data.py
```

The build validates the house schema — provenance codes, source refs, CONUS coordinates, monotonic timelines — and regenerates `data/facilities.js` for the browser. It refuses to emit anything that doesn't pass. That validator *is* the editorial standard.

## What's on the map (v0.1, as of July 2026)

| Campus | County | Power | Planned |
|---|---|---|---|
| Colossus 1 & 2 + MACROHARDRR (xAI) | Shelby TN / DeSoto MS | onsite gas | ~2.3 GW |
| Stargate Abilene (Crusoe/Oracle/OpenAI) | Taylor, TX | grid + gas + wind | 1.2 GW |
| Stargate network (six more counties) | TX/OH/AR/WI | grid/gas | >7 GW |
| Meta Hyperion | Richland Parish, LA | Entergy CCGT + solar | 5 GW |
| Meta Prometheus / El Paso | Licking OH / El Paso TX | mixed / renewable | ~2 GW |
| Project Rainier (AWS × Anthropic) | St. Joseph, IN | grid — first to 1 GW | 2.2 GW |
| AWS Salem Township | Luzerne, PA | nuclear (Susquehanna) | 960 MW |
| Microsoft Fairwater | Racine WI / Fayette GA | grid | ~4 GW |
| Galaxy Helios (CoreWeave) | Dickens, TX | grid | 1.6 GW |
| Legacy anchors (MSFT West Des Moines, Google Council Bluffs) | Polk / Pottawattamie, IA | grid/renewable | — |

## License

MIT — see [LICENSE](gigawatt-race/LICENSE). The underlying records belong to the cited public sources.
