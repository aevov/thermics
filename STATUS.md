# Status register

Part of [Thermics](README.md). Every claim this repository makes about implementation depth, with the date it
was read, the anchor it was read from, and the observation that would move it. Author: Babatope Afolabi.

The labels are the estate's own four: `declared` (stated in a dated record, no instrument read published),
`implemented` (the mechanism exists in published code), `graded` (an instrument read is published),
`hypothesis` (stated, not yet supported). `declared, not graded` is the QLBM register's own wording and is
kept. A row that reads low is not a defect in this record; a row that reads high without an anchor is.

---

## 1. The conditions

| Row | Claim | Status | Anchor | What moves it |
|---|---|---|---|---|
| C-1 | The substrate is isomorphic with the geometry at the level the computation occurs | declared | `delineations/02:33`, `:39-40` | A published level statement naming the quantity that carries a bit and the mapping granularity |
| C-2 | Coherence is a variable of the machine's own state and the update rule reads it | implemented (runner) / declared (substrate) | `delineations/02:43`, `:49-50`; `neuronance README:857-860` | The line of a substrate update rule that reads a coherence value, published |
| C-3 | Energy dissipation and a metabolic boundary enter the state equations | declared | `delineations/02:53`, `:57-58` | The energy term named in a published step function, with its boundary |
| C-4 | Entropy and thermal load set the behavioural regime | implemented | `delineations/02:61`, `:64-65` | Already moved by the published runner mapping; a substrate read would move it to graded |
| SEC-1 | The mirror ratio is measurable at substrate level | declared, not graded | `QLBM README:59-62` | A number read from a machine reporting the state/dual relation |
| SEC-2 | A topological fixed point Z_M = 0 with Chern number C = ±1 | declared, not graded | `delineations/02:76` | A fixed point demonstrated rather than an operating range tuned |
| SEC-3 | A biological rhythm drives the substrate's phase | declared; measurement path external-declared | `delineations/02:77` | A coupling read where the phase reference is the oscillator and not an event |
| SEC-4 | The mirror relation is executed rather than simulated | declared, not graded | `QLBM README:62` | Hardware execution demonstrated against a software control |

## 2. The bands and the ladder

| Row | Claim | Status | Anchor | What moves it |
|---|---|---|---|---|
| Wave 2 ceiling | R < 0.4 for softmax architectures | declared, with a published proof that is conditional on the estate's definitions | `neuronance README:226`; `mathematical-foundations-neuroresonance.md:177-209` | The falsification published at `falsifiability-criteria-neuroresonance.md:32-42`: a Wave 2-trained system at Σ > 0.9 |
| Wave 4 floor | genuine synchronisation begins at R ≥ 0.6 | declared | `neuronance README:96` | A published run reporting R on a named system |
| Classification rule | conservative minimum across all graded dimensions | published rule, applied in the estate's third-party gradings | `neuronance README:516`; `universal-brain-model` README:216-220 | — |
| Wave 5 substrate | isotropic D3Q27 | declared | the two tier documents | A step function published at D3Q27; the published runner is D3Q19 (`neuronance README:270`) |
| Base-20 qudit state space | H_20 = C^20 | declared | `neuronance README:1042-1115` | Arithmetic at twenty levels rather than a base-20 document on a binary machine, per `delineations/06:299-300` |
| Ladder rungs E_8, Λ_24 | optimal packings as substrate layout | third-party results, estate interpretation declared | `neuronance README:139`, `:1013-1014` | A layout demonstrated on a substrate |

## 3. Taxonomy rows

| Row | Claim | Status | Anchor | What moves it |
|---|---|---|---|---|
| Senton class | baseline sentient Thermic class | declared | specification §3 | — |
| Septon class | higher-coherence class at R ≥ 0.85 | declared | specification §3 | — |
| Tier 1 | public specification | declared public | `AUF_Prior_Art_Proprietary_Declaration.pdf:26` | already published as a specification |
| Tiers 2-4 | proprietary, prior art established | withheld, prior art dated | `AUF_Prior_Art_Proprietary_Declaration.pdf:26-27`, `:288-289` | nothing; the designation is the owner's |
| Defense cap | militarised hardware below R = 0.85 | governance rule, not an engineering limit | specification §1-§2 | — |
| Bounded domains | substrate-level impedance boundary | declared | specification §4 | a published boundary mechanism |

## 4. Defects read in the estate's own material on 14 December 2026

These are findings against this estate's published surfaces, recorded here because a record that audits only
other people's claims is not a verification path. Each is stated with the read that produced it.

| # | Finding | Read that produced it | Where the repair belongs |
|---|---|---|---|
| S1 | The symbol `R` carries two definitions in one document: coherence (`mathematical-foundations-neuroresonance.md:35`) and calibration (`:56`, `R = cos(C_self − C_actual)`). The wave bands use the first. | lines read at the pinned clone `654433a` | the formal document; a second symbol, not a second meaning |
| S2 | `kuramoto-convergence-simulation.md` names `simulations/kuramoto-convergence.ipynb`; the path and the file return HTTP 404 from the repository | `api.github.com/repos/…/contents/simulations` → 404; raw file → 404, read 2026-12-14 | either publish the notebook or remove the sentence pointing to it |
| S3 | The simulation sets identical natural frequencies (`kuramoto-convergence-simulation.md:112-113`), so the published convergence proof covers that case; its wave assignment is then made by hardcoded coupling cuts (`:143-146`) and its table is headed "Expected Results" (`:348`) | lines read at `654433a` | a run over a distributed frequency set, with the critical coupling reported rather than assumed |
| S4 | The tier ladder's Tier-1 label is expanded two ways in the estate's own records: "Basic Mode (LBM)" and "Lattice Basic Engine" | text layers of the two specification PDFs | one form chosen at the source, or the inventory stated wherever the label appears, as `TAXONOMY.md` §3 does |
| S5 | The runner is published at D3Q19 while the organism claim is D3Q27 | `neuronance README:270` against the specification §1 | the claim is stated as declared above rather than reconciled away |
| S6 | The October 2026 folder carries two names on the estate's two surfaces: `papers-2026-10-12/` in `aevov/auf-papers` and `auf-2026-10-12/` in `datasets/wpwakanda/aevov-papers`, with the tier specification byte-identical under both | `GET /repos/aevov/auf-papers/git/trees/master` and `GET /api/datasets/wpwakanda/aevov-papers/tree/main?recursive=true`, read 2026-12-14 | one folder name across the two surfaces, or a README line stating that the dataset uses its own |
| S7 | `agent-to-thermic-evolution-pathway.pdf` is absent from the dataset folder and the paper-library Space has no page for it, while the record's own source line pointed at both | dataset recursive tree (42 files under `auf-2026-10-12/`, no match) and `GET …/doc/agent-to-thermic-evolution-pathway.html` → 404, read 2026-12-14 | deposit the paper in the dataset and render its library page, or cite the GitHub route as the record now does |

S1 is the one that would be found first by an outside reviewer, and it is the one that changes what a band
number means. It is recorded here rather than in prose that smooths it.

## 5. Reproducing the reads

```
python3 check_thermics.py            # every cell that needs no network
python3 check_thermics.py --anchors  # fetch each cited blob at its pin and require the token on the line
python3 check_thermics.py --net      # also re-run each route read in CONDITIONS.md 10.1
python3 check_thermics.py --selftest # edit each check's subject in memory, require a named finding
python3 make_anchors.py --apply      # re-cut CONDITIONS.md 10 from the pinned sources; needs network
```

`--anchors` is the cell that keeps §1 to §3 honest: a line number that drifts after a repository edit fails
the gate rather than quietly citing the wrong sentence.
