# Contributing

The single most valuable contribution: **upgrade an `M` to an `S`** by finding the utility filing, permit, or credible report that pins a number down.

## Workflow

1. Edit `data/facilities.json` only — never `data/facilities.js` (generated).
2. Add your source to the `sources` array with a short stable `id`, then reference it in the field's `refs`.
3. Set `prov` honestly: `S` needs a citation that would survive a fact-check; targets and estimates are `M`. Future-dated milestones are always `M`.
4. Run the pipeline: `python3 scripts/build_data.py && python3 scripts/make_sources_md.py`
5. If the validator passes, commit `facilities.json`, `facilities.js`, and `SOURCES.md` together.

## Adding a facility

Inclusion bar: ≥100 MW planned AI-primary load with a public county-level location. Copy an existing entry as a template — the validator will tell you what's missing.

## Style

- MW = facility load online (IT + overhead), per METHODOLOGY.md §2.
- When sources conflict, plot the conservative independent estimate and put the claim in the label.
- Timeline labels are one sentence, present tense, specific: "First 500 MW complete", not "Progress continues."
