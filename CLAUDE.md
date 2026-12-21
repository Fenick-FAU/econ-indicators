# Economic Indicators page — rules for changes

- **Anchors are permanent.** Course slides link to `#<id>` and to the sub-anchors
  `#<id>-numbers`, `#<id>-what`, `#<id>-measured`, `#<id>-course` (and `#<id>-compare`).
  Never rename or remove one once it has been deployed. `anchors.txt` is append-only.
  Titles can change; ids cannot. `scripts/check_anchors.py` enforces this in CI, including
  against the live site.
- **Sourced facts only.** Every methodology fact (sample sizes, frequencies, release timing,
  definitions) must cite the producing agency's own documentation via a `[[key]]` citation
  defined in `content/sources.py`, with the date it was checked. Facts that can't be confirmed
  go in a section's `pending` list, never into the text.
- Label projections as projections. Note definitional differences next to country comparisons.
- Numbers come from `data/*.json`, written only by the workflow's fetch scripts. Never hand-edit
  or commit made-up data; tests use synthetic fixtures in temp folders only.
