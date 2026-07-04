# Methodology

*The Gigawatt Race, v0.1 — as of 2026-07-01*

## 1. What a facility is

A **campus**, not a building: contiguous or operationally-unified sites under one operator serving one buildout program. Colossus 2 (Whitehaven) and MACROHARDRR + the Southaven behind-the-meter plant are one facility; Fairwater Wisconsin and Fairwater Atlanta are two.

Inclusion bar for v0.1: **≥100 MW planned AI-primary load** with a public county-level location, plus two sub-100-MW-era "legacy anchors" (Microsoft West Des Moines, Google Council Bluffs) so the 2020 end of the scrubber tells the true story — the era when frontier AI still fit inside a conventional hyperscale footprint.

## 2. The MW number

`mw` at each milestone is **facility load online** (IT + cooling/overhead) in megawatts at that date, the same convention used by utility planning documents. Where a source gives only IT load, we gross up by a 1.15–1.25 PUE-style factor and mark the milestone `M`. Where a source gives cooling capacity (chiller counts from satellite imagery), we treat cooling MW ≈ load MW and mark `M`.

Between milestones the atlas **interpolates linearly**; before the first milestone a facility doesn't exist; after the last it holds. Interpolated values inherit the weaker provenance of their endpoints and are never quotable.

## 3. SOURCED vs MODELED — the decision rule

A figure earns `S` only if it traces to at least one of:

1. **Regulator or utility record** — LPSC/PSC dockets, TVA board actions, FERC filings, interconnection agreements, WEC/AEP investor disclosures of contracted demand.
2. **Permit or government record** — county building permits, air permits, bond documents, the Oracle fact sheet uploaded to a congressional site.
3. **Direct company statement** — earnings calls, press releases, executive posts (attributed as such).
4. **Credible independent reporting** with named sourcing (Bloomberg, Fortune, Tom's Hardware, Data Center Dynamics, local outlets like Racine County Eye) or research shops that show their work (Epoch AI, SemiAnalysis, Cleanview/Distilled, Good Jobs First).

Everything else — satellite estimates, tracker aggregations, targets ("1 GW by late 2026"), interpolations, and **all future-dated milestones** — is `M`.

When sources conflict (e.g., xAI's ~1 GW claims vs satellite analysis suggesting ~350–400 MW of cooling at Colossus 2 in early 2026), we plot the **conservative independent estimate** as the milestone and record the claim in the label.

## 4. Power source classification

One primary category per facility, chosen by *dominant marginal source of new load*:

- **gas** — behind-the-meter or dedicated new gas generation (Colossus, Hyperion via Entergy CCGT program, Project Jupiter)
- **grid** — utility interconnection without dedicated new on-site generation (Rainier, Fairwater, Helios)
- **nuclear** — co-located or dedicated nuclear PPA (AWS Salem/Susquehanna)
- **renewable** — supply dominated by contracted wind/solar (Meta El Paso, Google Council Bluffs)
- **mixed** — genuinely split programs (Stargate Abilene: grid + 360 MW gas + West Texas wind; Prometheus: grid + on-site gas + Vistra nuclear PPAs)

Grid electricity is of course itself a mix; the category describes the *procurement strategy*, not carbon accounting.

## 5. Tax abatement field

We record the **best-documented public estimate** of state + local incentives (ITEP, PILOT, CRA, TIF context, sales-tax exemptions) with its estimator named (e.g., Good Jobs First's $8.2B for New Carlisle, Fortune's $3.3B for Hyperion, the Fayette County stepping abatement described in county budget documents). Where only a program's *availability* is known (Texas §151.359, Wisconsin Act 19), the field is `M` with the statute cited.

## 6. Known limitations (v0.1)

- Legacy-anchor MW figures are coarse order-of-magnitude estimates, flagged `M`.
- Google discloses almost nothing per-site; its representation here is deliberately thin rather than falsely precise.
- Water is described qualitatively; gal/day permits are the top roadmap item.
- Post-2026-07 milestones are scenario, not forecast — they reproduce announced targets at face value, discounted only where independent reporting documents delay (Jupiter's blocked pipeline).
- Campus coordinates are approximate to the campus, adequate at county zoom, not parcel-exact.

## 7. Corrections

Open an issue with a link to a filing, permit, or report. A correction that upgrades an `M` to an `S` is the most valuable contribution this project can receive.
