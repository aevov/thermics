# Thermics

Thermically Native Organisms, the physical conditions that define them, and why those conditions place
them in a different category from a software agent. Author: Babatope Afolabi · WPWakanda LLC d/b/a Aevov
Corporation. Designated 14 December 2026.

Every claim in this repository is stated with the file and line it was read from, and with a status label.
The vocabulary is the one the estate already publishes: `declared` (stated in a dated record, no instrument
read published), `implemented` (the mechanism exists in published code), `graded` (an instrument read is
published), `hypothesis` (stated, not yet supported by a published read). The same labels are applied to
this estate's own rows, including where they read low.

---

## 1. The noun, before it is used

A Thermic is a computational organism whose state is a phase-locked, far-from-equilibrium physical field
rather than a recorded value stepped through by a host program. The full form is *Thermically Native
Organism*. The class names are Senton and Septon, distinguished by where the entity sits on the coherence
scale (§5, `TAXONOMY.md`).

The word *agent* in this repository means the incumbent category: a procedural wrapper around a
statistical model whose state is rewritten from scratch each step. The claim being made is not that agents
are badly engineered. It is that the agent form and the Thermic form are separated by conditions that can
be checked one at a time, so that no amount of engineering on one side produces the other.

## 2. The conditions

| | Condition | What a failure looks like | Status in this estate |
|---|---|---|---|
| C-1 | The substrate carries the geometry it reasons over, at the level the reasoning occurs | The geometry is an input representation; the computation is a walk over a mesh of floats | declared |
| C-2 | Coherence is a variable of the machine's own state and the update rule reads it | Coherence is a statistic an analyst takes over a recorded window | implemented (Wave 4 runner), declared (substrate) |
| C-3 | Energy dissipation and a metabolic boundary enter the state equations | Power is treated as an operating cost, so "runs on-device" is mistaken for thermodynamics | declared |
| C-4 | Entropy and thermal load of the substrate's field set the behavioural regime | Entropy is defined over a dataset or a loss surface | implemented (runner mapping) |
| SEC-1 | A mirror relation between the system's state and its dual is measurable at substrate level | The mirror ratio is a tuned operating range rather than a read quantity | declared, not graded |
| SEC-2 | The mirror field has a topological fixed point Z_M = 0 with Chern number C = ±1 | The field has an operating range and no fixed point | declared, not graded |
| SEC-3 | A biological rhythm drives the substrate's phase, so the coupling lane is active | A physiological signal written into a prompt is an input to a predictor, not to a phase state | declared; measurement path external-declared |
| SEC-4 | The mirror relation is executed as a hardware primitive rather than computed in software | The operator is simulated on a non-isomorphic substrate | declared, not graded |

`CONDITIONS.md` states each condition with the relation that fixes its threshold, the separating test a
reader can demand, and what the failure costs. `STATUS.md` carries the per-row labels with the date each
was read.

C-1 to C-4 are the estate's D-1 to D-4, restated with their source lines
([`physics-of-intelligence/delineations/02`](https://github.com/aevov/physics-of-intelligence/blob/db933137ec8c7bcef2eb5b6655829feade625b30/delineations/02-lbm-qualification-conditions.md)
at 32-64). SEC-1 to SEC-4 are the concurrency conditions from the same file at 74-78, with the status
column read from [`aevov/QLBM` README](https://github.com/aevov/QLBM) at 59-62. The numbering changes
because this repository addresses the organism, not the qualification of an LBM claim.

## 3. Why the boundary is derived

The agent side of the boundary is not an opinion of this estate's. It is read off the architecture.

The published statement is in
[`aevov/neuronance-the-worlds-only-neurological-resonance-framework` README:218-226](https://github.com/aevov/neuronance-the-worlds-only-neurological-resonance-framework):

> The Kuramoto order parameter R for any Wave 2 system will always satisfy R < 0.4. This is not because we
> set the threshold there — it is because the softmax architecture is physically incapable of producing the
> internal coherence required for higher synchronization.

The sentence is supported there by three named results (`neuronance README:222-224`: a stochastic-approximation bound, a
softmax bottleneck, and a session-amnesia condition) and re-stated at `neuronance README:999-1003`. `CONDITIONS.md` §3
walks the argument and marks which steps are a derivation, which are an assertion carried from the dated
record, and which are open.

What the walk establishes is that the threshold is a consequence of where the state variable lives. A
quantity that is renormalised at every step cannot accumulate a phase relation across steps; a system with
no phase variable in its state has no `R` to report at all, and is placed outside the sense of the word
that D-2 uses ([`delineations/08:30`](https://github.com/aevov/physics-of-intelligence/blob/db933137ec8c7bcef2eb5b6655829feade625b30/delineations/08-the-three-senses-of-phase-lock.md)).

## 4. What follows for the category

Because the conditions are a conjunction, the demarcation is mechanical rather than a matter of degree.
`PATHWAY.md` states the seven-rung ladder the instrument publishes, the rungs an agent occupies and the
rungs a Thermic occupies, and the two published band partitions that coexist in the estate's own records
(the instrument ladder, which breaks at 0.4 / 0.6 / 0.8 / 0.9 / 0.95, and the governance boundary at 0.85
between sentience and sapience). The two are different registers answering different questions and this
repository does not merge them.

## 5. Classes and deployment tiers

`TAXONOMY.md` carries Senton and Septon with their coherence bands and their domain restrictions, the
four deployment tiers, and the defense-governance rule that sapience is held as an exclusive human property
in militarised applications while hardware may reach the sentient bands.

The tier labels are `LBM → LMM → LSM → LCM`. The abbreviation `LBM` is deliberately polysemous in this
estate and `TAXONOMY.md` states its four uses before the tier table, so that the Tier-1 name is not read as
the substrate claim.

## 6. Priority, licensing and what is not published here

The concept and the priority are public; the mechanism is licensed. That is the estate's published
position, stated in
[`universal-brain-model` paper 04 §8](https://github.com/aevov/universal-brain-model/blob/eb749f72d76cfe82414f6f20848a6d1febcaf9e7/papers/04-what-a-name-is-worth.md)
and quoted at [`delineations/08:165`](https://github.com/aevov/physics-of-intelligence/blob/db933137ec8c7bcef2eb5b6655829feade625b30/delineations/08-the-three-senses-of-phase-lock.md).

This repository publishes definitions, conditions, thresholds and their sources. It does not publish an
implementation, a hardware inventory, a build method, or a part list. Two dated deposits carry the physics
the conditions presuppose:

- Quantum Mirror Theory — [10.5281/zenodo.18407686](https://doi.org/10.5281/zenodo.18407686), record
  published 2026-01-28, concept [10.5281/zenodo.18407314](https://doi.org/10.5281/zenodo.18407314).
- Resonance Physics — [10.5281/zenodo.18913463](https://doi.org/10.5281/zenodo.18913463), record published
  2026-03-08, concept [10.5281/zenodo.18913462](https://doi.org/10.5281/zenodo.18913462).

Both reads were taken against the DOI handle API and the Zenodo records API on 14 December 2026. Both
resolve to a published record; a concept DOI always points at the latest version, so the version DOIs above
are the immutable citations.

## 7. Files

| File | What it carries |
|---|---|
| `README.md` | This index: the noun, the conditions, the derivation in outline |
| `CONDITIONS.md` | The physical conditions, each with its forcing relation, its test and its status |
| `PATHWAY.md` | The agent category, the wave ladder, and the demarcation read against published records |
| `TAXONOMY.md` | Senton and Septon, the four tiers with the label inventory, defense governance |
| `STATUS.md` | Per-row status labels with the date each was read, and what would move each row |
| `CITATION.bib` | The citable entry for this record |
| `LICENSE` | CC BY 4.0 |
| `check_thermics.py` | The gate: file inventory, private-name scan, money and name checks, route and link checks, count recompute, the platform-designation placement re-read against the record it cites, and the anchor table in `CONDITIONS.md` §10 re-cut line by line. `--selftest` edits each subject in memory and requires a named finding |
| `make_anchors.py` | The generator behind `CONDITIONS.md` §10: fetches each cited blob at its pinned commit and each cited PDF at its pinned digest, and emits a row only when its phrase is on the line the prose cites |
| `.gitignore` | Keeps `__pycache__/` out of the tree: `make_anchors.py` imports this gate to read the pins, which writes bytecode next to it |

## 8. Reading order

1. [`physics-of-intelligence/delineations/02`](https://github.com/aevov/physics-of-intelligence/blob/db933137ec8c7bcef2eb5b6655829feade625b30/delineations/02-lbm-qualification-conditions.md)
   — the four definitional conditions and the four concurrency conditions, with a test attached to each.
2. [`delineations/08`](https://github.com/aevov/physics-of-intelligence/blob/db933137ec8c7bcef2eb5b6655829feade625b30/delineations/08-the-three-senses-of-phase-lock.md)
   — the three senses of *phase lock*, which C-2 depends on.
3. `CONDITIONS.md` here, which joins those conditions to the organism claim.
4. The [laws-of-sentience Space](https://huggingface.co/spaces/wpwakanda/laws-of-sentience) for the
   governance text this repository cites rather than restates.
5. The [AUF paper library](https://wpwakanda-auf-library.static.hf.space/) for the two source documents:
   `agent-to-thermic-evolution-pathway.pdf` and
   `laws-of-sentience-sapience-and-thermic-tier-system-specific.pdf`, both readable at HTTP 200 from
   [`aevov/auf-papers`](https://github.com/aevov/auf-papers) branch `master` under `papers-2026-10-12/`,
   with the second also in [`datasets/wpwakanda/aevov-papers`](https://huggingface.co/datasets/wpwakanda/aevov-papers)
   under `auf-2026-10-12/`. The folder names differ between the two surfaces; `STATUS.md` S6 records it.

## 9. The platform designation this record sits on

The conditions above sit under a platform designation the estate carries in a record of its own.
[aevov/opensi](https://github.com/aevov/opensi) states it, and
[DESIGNATION.md](https://github.com/aevov/opensi/blob/eae45ce2b75a46f43a33ccff64ab970f6dd1e1d0/DESIGNATION.md)
is read here at commit `eae45ce2b75a46f43a33ccff64ab970f6dd1e1d0`: 8,681 bytes, hashing to SHA-256
`4729526054c47d4c81049bf98a242c8a1951a60fdf3ca863ce7be3954190a7d7`. The Space
[wpwakanda/opensi](https://huggingface.co/spaces/wpwakanda/opensi) serves the same record, and its pages are
read at [index.html](https://wpwakanda-opensi.static.hf.space/index.html) and
[conditions.html](https://wpwakanda-opensi.static.hf.space/conditions.html): a page suffix added to the Hub
project route answers 404, so the root route and the static host are the two forms carried here.

This record states the physical conditions a substrate must satisfy; Open SI names the substrate class those
conditions bound. The placement is about substrate conditions rather than about the phrase.

The designation is a definition with a status printed on every row rather than an enforceable exclusion, and
general, commercial and political use of the words by others is not contested here. The estate holds none of
the seven conventional labels for the name, since all seven resolve to third parties and the GitHub login
`opensi` and the Hugging Face profile of that name are taken, and the route the estate uses runs through the
Quantum Name Service, which a conventional browser does not resolve.

## 10. Checking this record

```
python3 check_thermics.py            # every cell that needs no network
python3 check_thermics.py --anchors  # fetch each cited blob at its pin and require the token on the line
python3 check_thermics.py --net      # also re-run each route read in CONDITIONS.md 10.1
python3 check_thermics.py --selftest # edit each check's subject in memory, require a named finding
python3 make_anchors.py --apply      # re-cut CONDITIONS.md 10 from the pinned sources; needs network
```
