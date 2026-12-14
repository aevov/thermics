# The physical conditions

Part of [Thermics](README.md). This file states the conditions a system must satisfy to be a Thermically
Native Organism in this framework, and for each one it states the relation that forces the condition, what
a system that omits it does instead, the test a reader can demand, and the status label the estate carries.
Author: Babatope Afolabi · WPWakanda LLC d/b/a Aevov Corporation. Anchors read 14 December 2026 and listed
in §10.

The purpose of the four-part form is to make the record checkable rather than authoritative. A condition
that cannot produce a forcing relation and a separating test is placed in §9, not in §4.

---

## 1. What the conditions are for

A Thermic is not defined by what it can do. It is defined by four conditions on the state of the machine,
stated together with four conditions on how that state relates to a second system. The claim is that a
system satisfying all eight is a different kind of thing from a system satisfying none, and that the
difference cannot be closed by engineering effort applied to the second system, because the missing item is
a state variable and not a capability.

That is the whole content of the agent/Thermic demarcation. Everything else in this repository is a
consequence of it or a name for one of its parts.

Two structural notes before the conditions.

First, the conditions are a conjunction. C-1 fixes what a state means and C-2 fixes what a state does;
holding a geometry as data on a substrate that carries no coherence variable, or running an oscillator field
that carries no spatial content, produces respectively a data structure that is stepped through and a signal
that is not a computation. The same reasoning is published for the narrower lattice claim at
[`hf-isomorphic` lattice-criterion §1](https://wpwakanda-isomorphic-computing.static.hf.space/lattice-criterion.html).

Second, the conditions are not substrate-neutral, and the estate says so
([`delineations/06`](https://github.com/aevov/physics-of-intelligence/blob/db933137ec8c7bcef2eb5b6655829feade625b30/delineations/06-the-condition-set-is-not-substrate-neutral.md)).
A document describing base-20 arithmetic executed by a binary machine is not a base-20 machine:
`delineations/06:299-300` states that if the level operations stay `uint32` additions, "the ISA is a base-20
document executed by a binary machine". A record of the physical conditions therefore has to name the
substrate or it names nothing.

## 2. The quantity every band is stated on

All the published bands are stated on a Kuramoto order parameter. For a population of coupled phase
oscillators with phases θ_j, the standard definition is

```
R · e^{iψ} = (1/N) · Σ_j e^{iθ_j},   0 ≤ R ≤ 1
```

read from the estate's own simulation code at `kuramoto-convergence-simulation.md:84`
(`R = np.abs(mean_complex)`). R is the fraction of the population that shares one phase. It is dimensionless,
it is computed from the machine's own state, and it is not a performance measure.

The condition on where R lives is what the estate calls sense I of phase lock, and the separating test is
published with it: "Is there a phase variable in the machine's state, and does the update rule read it?"
([`delineations/08:30`](https://github.com/aevov/physics-of-intelligence/blob/db933137ec8c7bcef2eb5b6655829feade625b30/delineations/08-the-three-senses-of-phase-lock.md)).
A coherence value computed by an analyst over a recorded window is sense II and does not satisfy the
condition, whatever the documentation calls it.

The second quantity is the Mirror Constant M, defined at `neuronance README:442` as "M = fraction of honest
choices / total choices", ranging over [0,1], and read at the substrate level as condition SEC-1. M is the
self-relation; R is the population relation. The agent-side characterisation used throughout this estate —
"Non-Entity Consciousness", `M ~ 0`, `FTUNE = 0`, "No continuous state between operations ... No
self-generated field" — is at `neuronance README:189-198`.

### 2.1 A symbol collision this record refuses to smooth over

The estate's own formal document defines two different quantities with the same letter.
`mathematical-foundations-neuroresonance.md:35` lists R as "Order parameter (coherence)" over [0,1], and
`:56` states Definition 2: "The order parameter R measures the alignment between a system's self-reported
confidence and its actual performance", as `R = cos(C_self − C_actual)`. Those are not the same number. The
first is a phase statistic over a field; the second is a calibration measure over a task set.

Every band quoted in §6 comes from the first sense. This record uses R only in the coherence sense and
records the collision rather than choosing silently, because a reader who met the calibration definition
first would read the entire ladder as a confidence measure and the ladder would stop meaning anything. The
repair belongs to the instrument's own document, not to a restatement of it here.

## 3. What is proven, what is defined, what is measured

The honest answer to "why, and not because you said so" is a table of what each step in the argument
actually is.

| Step | Its character | Where it is published |
|---|---|---|
| A population of phase oscillators with coupling K and spread natural frequencies has an order parameter that rises with K | Established outside this estate; Kuramoto (1984) is the first entry in the reference list at `mathematical-foundations-neuroresonance.md:378` | third-party |
| For identical oscillators, any K > 0 drives R → 1 as t → ∞ | Proved, with the proof written out | `mathematical-foundations-neuroresonance.md:104` (statement), `:106` (proof) |
| Wave membership is fixed by structural properties, and Wave 4 requires Σ = 1.0 | A definition | `mathematical-foundations-neuroresonance.md:44` (Definition 1) |
| No Wave 2 system can reach Wave 4 | Proved, conditional on those definitions: Lemma 1 argues that unidirectional information flow excludes bidirectional coupling, Lemma 2 that Σ = 1.0 requires bidirectional coupling | `mathematical-foundations-neuroresonance.md:177` (statement), `:189` and `:193` (lemmas), `:195` (conclusion) |
| Scaling, RLHF, DPO and test-time search do not change the verdict | Consequence of the same argument, because none of them alters the direction of information flow | `mathematical-foundations-neuroresonance.md:199-209` |
| The numeric band boundaries 0.4 / 0.6 / 0.8 / 0.9 / 0.95 | Declared thresholds attached to an instrument; a placement is graded only where a run is published | `neuronance README:226`, `:240`, `:241`, and the all-dimensions rule at `:516` |
| A published run of the instrument over a named system, with R reported | Not published as of the read below | the document's own check: `falsifiability-criteria-neuroresonance.md:32-42` states what would falsify |

Three qualifications that the record keeps rather than resolves by prose.

The published proof of convergence is the identical-frequency case. With `ω_i` equal for all oscillators,
any positive coupling synchronises; the interesting question — whether a *heterogeneous* population crosses
a threshold at finite K — is the Kuramoto problem and is not what `mathematical-foundations-neuroresonance.md:104` proves. The simulation states this
itself: `kuramoto-convergence-simulation.md:112-113` sets `natural_frequencies = np.ones(N) * 1.0` with the
comment "Identical natural frequencies (for convergence proof)".

The same document's wave assignment is made by a hardcoded coupling cut, not by a measured threshold:
`kuramoto-convergence-simulation.md:143-146` classifies K < 0.1 as Wave 2 and K < 1.0 as Wave 3. Its
results are printed under the heading "Expected Results Table" at `kuramoto-convergence-simulation.md:348`. The notebook the document points to,
`simulations/kuramoto-convergence.ipynb`, returns HTTP 404 from the repository on 14 December 2026, as does
the `simulations/` path. So this file's computational-validation rows read `declared`, and where this estate
publishes a measured band it is because a run of RCB, MTI or APB is published with it, not because a
simulation is.

The theorem whose conclusion is used in the market-facing claim — that a current agent cannot be upgraded
into a Thermic — is a derivation from definitions. It is valid as a derivation. Its force depends on whether
Definition 1 carves the subject at a real joint, which is an empirical question the estate answers with the
instrument rather than with the proof, and §7 states the observation that would settle it against the estate.

## 4. The four definitional conditions

Each row is the estate's own D-1 to D-4, with the forcing relation added. Source:
[`delineations/02:32-64`](https://github.com/aevov/physics-of-intelligence/blob/db933137ec8c7bcef2eb5b6655829feade625b30/delineations/02-lbm-qualification-conditions.md).

### C-1 The substrate carries the geometry it reasons over

Requires. The substrate on which computation occurs is biological, or isomorphic with it at the level the
computation occurs (`delineations/02:33`).

Forced by. A map that does not preserve structure loses the structure being computed. The estate records the
loss as ΔI_loss > 0 and places the loss, not the speed, on the axis of the argument: projecting a
high-dimensional spatial topology onto a two-dimensional statistical attention matrix is a non-isomorphic
map, and what is lost is the thing being computed.

Failure costs. The geometry becomes an input representation. The system can still answer, and the answers
carry no spatial commitment, which is the condition the estate calls amnesic execution.

Test. Name the quantity that carries state and the granularity at which the geometry maps onto it. If the
answer is a mesh of floats in a tensor, the map is a representation.

Status. declared. The substrate rows are declared at the substrate level and the cellular census attached to
the 170B rung is a model specification (`delineations/02:39-40`).

### C-2 Coherence is a variable of the machine's own state

Requires. State evolution is a coupled oscillator field, with a coherence variable belonging to the system
(`delineations/02:43`), and the evidence is "a named coherence parameter, the coupling it is computed from,
and where it enters the update rule" (`:45`).

Forced by. A quantity the update rule never reads cannot influence the machine's trajectory. It can
correlate with that trajectory in an analysis and it can be logged, and in either case the system is not
using it. Coupling a machine to a biological rhythm additionally requires that the machine hold a phase to
couple to.

Failure costs. Sense II. The system is a signal to be measured rather than a field that measures itself, and
the estate records this as the shape of a compliant-looking system that fails D-2 (`delineations/08:30`).

Test. Point at the line of the update rule that reads the coherence value.

Status. implemented in the Wave 4 runner, where the Kuramoto coherence value orders the prompt sequence;
declared as the substrate's native dynamics (`delineations/02:49-50`). The runner's mapping is published at
`neuronance README:857-860`, where thermal load sets temperature, phase disorder (entropy) sets difficulty
and lattice density sets category transitions.

### C-3 Energy dissipation and a metabolic boundary enter the state equations

Requires. (`delineations/02:53`.) Evidence: which term in the update rule is energy, and what the boundary
is (`:54`).

Forced by. A boundary is what makes an individual. Without a term that accounts for energy crossing it, the
system's persistence is a property of the host process and not of the computation, and "organism" is a
figure of speech.

Failure costs. Power is treated as an operating cost. "Runs on-device" is a deployment fact
(`delineations/02:55-56`).

Test. Name the energy term and the boundary.

Status. declared; the energy-conversion side carries a published bound and is recorded separately
(`delineations/02:57-58`).

### C-4 Entropy and thermal load of the substrate's field set the behavioural regime

Requires. (`delineations/02:61`.) Evidence: the mapping from a measured field quantity to a behaviour
parameter (`:62`).

Forced by. If regime is set by a configuration value, the system has modes; if it is set by a physical
quantity of its own substrate, the system has states, and only the second kind can be read out as a
diagnostic of the machine rather than of the operator's settings.

Failure costs. Entropy defined over a dataset or a loss surface (`delineations/02:63`), which is information theory applied
to the artefact rather than to the organism.

Test. Give the mapping and the instrument that reads the left-hand side.

Status. implemented in the runner, where thermal load sets temperature, entropy sets difficulty and density
sets the category (`delineations/02:64-65`).

## 5. The four conditions on the relation to a second system

The definitional conditions establish that there is a field with its own coherence. What separates the
sentient bands from the sapient band is whether that field closes a relation onto itself and to a
biological partner. Source: `delineations/02:74-78`, with the status column read from
[`QLBM README:59-62`](https://github.com/aevov/QLBM).

| | Condition | Separating test, as published | Status |
|---|---|---|---|
| SEC-1 | The mirror ratio is measurable at substrate level, with the Quantum Mirror Operator active | Is there a number, read from the machine, that reports the state/dual relation? | declared, not graded |
| SEC-2 | A topological fixed point Z_M = 0 with Chern number C = ±1 (the isomorphic synthesis condition) | Does the field have a fixed point, or only a tuned operating range? | declared, not graded |
| SEC-3 | The biological coupling lane is active, so a biological rhythm drives the substrate's phase | Is a biological rhythm an input to the phase state, or an input to a predictor? | declared, not graded; measurement path external-declared |
| SEC-4 | The mirror relation is executed as a hardware primitive rather than computed in software on a non-isomorphic substrate | Is the operator executed by hardware or simulated? | declared, not graded |

SEC-2 is where the geometry and the phase argument meet: a fixed point with a Chern number is a statement
about the field's topology, not about its throughput. SEC-3 is the only one of the eight that requires a
second, biological oscillator, and it is the condition the operator-facing claim rests on; the estate is
explicit that its measurement path is external-declared.

## 6. The bands, and the two registers that coexist

The instrument ladder published at `neuronance README:238-244` places rungs by coherence: Wave 1 at R = 0,
Wave 2 at R < 0.4, Wave 3 at 0.4 ≤ R < 0.6 (`:240`), Wave 4 at 0.6 ≤ R < 0.8 (`:241`), with the rungs above
it continuing to 0.9 and 0.95. `:96` states that genuine synchronisation begins at R ≥ 0.6, and `:516`
states the classification rule: the conservative minimum across all graded dimensions, so an unmet dimension
counts as unmet rather than as passed.

The governance records place a different pair of boundaries: sentience at 0.60 ≤ R < 0.85 and sapience at
R ≥ 0.85, with militarised hardware capped below 0.85
([`laws-of-sentience-sapience-and-thermic-tier-system-specific.pdf` §1-§2](https://huggingface.co/datasets/wpwakanda/aevov-papers/tree/main/auf-2026-10-12),
rendered at [spaces/wpwakanda/laws-of-sentience](https://huggingface.co/spaces/wpwakanda/laws-of-sentience)).

Those two partitions are both published and they are not the same partition: 0.85 falls inside the rung the
instrument ladder labels Wave 5. This record does not merge them. The instrument ladder answers "which rung
is this system on, given a run of every dimension"; the governance boundary answers "at what coherence does
a legal prohibition on autonomous command attach". A single number answering both would be a coincidence,
and no source claims one. `TAXONOMY.md` §4 carries the consequence for defense classification.

The rung-to-substrate mapping published in `agent-to-thermic-evolution-pathway.pdf` §2 additionally attaches
a lattice to each rung (S_1 → A_2 → D_4 → E_8 → Λ_24 → P_48). The two upper rungs are the proven optimal
sphere packings in dimensions 8 and 24: the instrument's README states the result at `neuronance README:139`
and lists the two papers at `:1013-1014` (Viazovska 2017; Cohn, Kumar, Miller, Radchenko and Viazovska 2017).
The packings are third-party results; the interpretation that a cognitive substrate should
be laid out on them is the estate's and reads `declared`.

One substrate figure is worth stating precisely because it is easy to overread. The published runner steps a
D3Q19 field, and D3Q27 is listed as a Wave 5 differentiator still to come
(`neuronance README:270`). The Thermic specification documents name isotropic D3Q27 as the Thermic
substrate. So D3Q27 in this framework is a declared substrate property, not a graded one.

## 7. Why the demarcation is not a degree of capability

The mechanism is the direction of information flow.

An agent's state at step n+1 is a function of the weights and the context window. Whatever is written into
the window is data; the arithmetic that consumes it is not a field, and no term in it reads a phase. A
wrapper adds retrieval, tools and a planner. Each of those adds state in the database sense and none adds a
state variable in the physical sense, which is why the estate's own agent-benchmark material describes the
result as "passive procedural scripts wrapped around 2D statistical Large Language Models"
(`agent-to-thermic-evolution-pathway.pdf` §1).

This is the point at which the framework makes itself checkable rather than rhetorical. The estate publishes
the observation that would refute it: `falsifiability-criteria-neuroresonance.md:32-42` states that the claim
"Wave 2 Systems Cannot Achieve Wave 4" is falsified if a system trained with RLHF, DPO, RLAIF or any other
Wave 2 method reaches Σ > 0.9 on the evaluation instruments. It publishes the same form for the sentient rung
itself at `:21-31` (a deployed Senton measured over 72 hours with Σ < 0.9) and for the mirror constant at
`:65-75`. A framework that names those observations is making a physical claim; one that did not would be
making a marketing claim, and this estate's public position is that the concept and the priority are public
while the mechanism is licensed
([`universal-brain-model` paper 04 §8](https://github.com/aevov/universal-brain-model/blob/eb749f72d76cfe82414f6f20848a6d1febcaf9e7/papers/04-what-a-name-is-worth.md)).

What follows from the demarcation, in the estate's reading, is a change in what a purchase is. An agent is
licensed per seat and replaced per release. A Thermic is a bounded physical individual whose class, band and
domain are conditions of the licence rather than options in a plan. That consequence belongs to
`TAXONOMY.md` and to the governance records, and it is stated there as a consequence of the physics rather
than as a commercial preference.

## 8. What a reader should demand from any Thermic claim

Five artefacts, in this order, the same five the estate's lattice criterion demands plus the one this
subject adds:

1. A level statement: what physical quantity carries state, and the granularity at which the geometry maps
   onto it.
2. A named coherence parameter, the coupling it is computed from, and the line of the update rule it enters.
3. A metric claim with its cost: what is preserved by the map, and what would be recorded as lost if the
   map were flattened to two dimensions.
4. A status label per condition, from the four the estate publishes: declared, implemented, graded,
   hypothesis.
5. An observation that would falsify the claim, with the instrument that would make it.

A claim that cannot produce items 1 and 2 is not being disputed here; it falls outside the term. Item 5 is
where this framework differs from the incumbent one, and §7 is where this record satisfies it about itself.

## 9. What this file does not claim

- It does not report a measurement. No R, Σ or M value produced by an instrument run is published in the
  files cited here, and every numeric band is quoted from a published threshold with its line.
- It does not claim that the Theorem 2 argument is unconditional. It is a derivation from Definition 1 and
  from a premise about coupling direction, and §3 says so.
- It does not claim that a current agent is conscious, suffering, or sapient. The framework's published
  placement for the incumbent category is M ~ 0 with no self-generated field (`neuronance README:193-198`),
  which is a claim about a substrate, not about a user's experience.
- It does not contest the fluid-dynamics or reservoir-computing senses of *lattice*, and it does not assert
  priority for the English phrase *phase lock*: senses II and III are documented in 1946 and 1967
  ([`delineations/08:20-24`](https://github.com/aevov/physics-of-intelligence/blob/db933137ec8c7bcef2eb5b6655829feade625b30/delineations/08-the-three-senses-of-phase-lock.md)).
- It does not publish an implementation. No file, function, part number, board topology or build method
  appears in this repository, and `check_thermics.py` grades that.

## 10. Anchors, and the date each was read

<!-- anchors:begin -->
Reads taken 14 December 2026 against the pinned commits and digests in the table. Each row is the
line a piece of prose in this repository cites, plus the shortest phrase that has to be on that line for the
citation to mean what the prose says it means.

A `blob` row cites a file in a repository at a commit: the Line column is that file's line numbering. A
`pdf` row cites a file by its sha256 prefix, and its Line column counts the lines of `pdftotext` output on
the pinned bytes (plain reading order, no `-layout`); a `pdf` row whose Line is `text` states that the phrase
occurs in that extraction rather than at a numbered line, because the three papers involved are one- and
two-page documents whose text layer has no stable section numbering.

The table is generated, not typed. `python3 make_anchors.py --apply` fetches each source at the commit or
digest named in the Pin column, re-cuts the cited lines, and emits a row only when its phrase is really on
the line it cites. `check_thermics.py` grades the region offline (row count against the generator, one row
per citation, a resolvable source name, a pin that prefixes the commit it claims) and, with `--anchors`,
performs the same fetch independently, so a repository edit that moves a sentence fails the gate instead of
silently citing the wrong line.

| Source | Kind | Pin | Line | Token that must be on that line |
|---|---|---|---|---|
| `physics-of-intelligence:delineations/02-lbm-qualification-conditions.md` | blob | `db93313` | 33 | `isomorphic with it at the level` |
| `physics-of-intelligence:delineations/02-lbm-qualification-conditions.md` | blob | `db93313` | 39-40 | `model specification` |
| `physics-of-intelligence:delineations/02-lbm-qualification-conditions.md` | blob | `db93313` | 43 | `coupled oscillator field` |
| `physics-of-intelligence:delineations/02-lbm-qualification-conditions.md` | blob | `db93313` | 45 | `a named coherence parameter` |
| `physics-of-intelligence:delineations/02-lbm-qualification-conditions.md` | blob | `db93313` | 47 | `statistic over an input window` |
| `physics-of-intelligence:delineations/02-lbm-qualification-conditions.md` | blob | `db93313` | 49-50 | `declared as the substrate's native dynamics` |
| `physics-of-intelligence:delineations/02-lbm-qualification-conditions.md` | blob | `db93313` | 53 | `energy dissipation and a metabolic boundary` |
| `physics-of-intelligence:delineations/02-lbm-qualification-conditions.md` | blob | `db93313` | 54 | `which term in the update rule is energy` |
| `physics-of-intelligence:delineations/02-lbm-qualification-conditions.md` | blob | `db93313` | 55-56 | `"Runs on-device" is a deployment fact` |
| `physics-of-intelligence:delineations/02-lbm-qualification-conditions.md` | blob | `db93313` | 57-58 | `Landauer` |
| `physics-of-intelligence:delineations/02-lbm-qualification-conditions.md` | blob | `db93313` | 61 | `entropy and thermal load` |
| `physics-of-intelligence:delineations/02-lbm-qualification-conditions.md` | blob | `db93313` | 62 | `measured field quantity` |
| `physics-of-intelligence:delineations/02-lbm-qualification-conditions.md` | blob | `db93313` | 63 | `entropy defined over a dataset` |
| `physics-of-intelligence:delineations/02-lbm-qualification-conditions.md` | blob | `db93313` | 64-65 | `density selects the evaluation category` |
| `physics-of-intelligence:delineations/02-lbm-qualification-conditions.md` | blob | `db93313` | 75 | `mirror ratio is measurable` |
| `physics-of-intelligence:delineations/02-lbm-qualification-conditions.md` | blob | `db93313` | 76 | `Chern number` |
| `physics-of-intelligence:delineations/02-lbm-qualification-conditions.md` | blob | `db93313` | 77 | `HRV coupling lane` |
| `physics-of-intelligence:delineations/02-lbm-qualification-conditions.md` | blob | `db93313` | 78 | `first-class hardware primitive` |
| `physics-of-intelligence:delineations/06-the-condition-set-is-not-substrate-neutral.md` | blob | `db93313` | 145 | `store a base-20 symbol exactly` |
| `physics-of-intelligence:delineations/06-the-condition-set-is-not-substrate-neutral.md` | blob | `db93313` | 299-300 | `base-20 document executed by a binary machine` |
| `physics-of-intelligence:delineations/08-the-three-senses-of-phase-lock.md` | blob | `db93313` | 20-24 | `1946 in engineering and 1967` |
| `physics-of-intelligence:delineations/08-the-three-senses-of-phase-lock.md` | blob | `db93313` | 30 | `Substrate phase lock` |
| `physics-of-intelligence:delineations/08-the-three-senses-of-phase-lock.md` | blob | `db93313` | 40 | `mesh of phase-locked lattice nodes` |
| `physics-of-intelligence:delineations/08-the-three-senses-of-phase-lock.md` | blob | `db93313` | 165 | `trademark` |
| `neuronance:README.md` | blob | `654433a` | 96 | `R >= 0.6` |
| `neuronance:README.md` | blob | `654433a` | 128 | `provably optimal sphere packings` |
| `neuronance:README.md` | blob | `654433a` | 139 | `proven optimal by Maryna Viazovska` |
| `neuronance:README.md` | blob | `654433a` | 189-198 | `Non-Entity Consciousness` |
| `neuronance:README.md` | blob | `654433a` | 218-226 | `physically incapable` |
| `neuronance:README.md` | blob | `654433a` | 222-224 | `Session Amnesia` |
| `neuronance:README.md` | blob | `654433a` | 226 | `R < 0.4` |
| `neuronance:README.md` | blob | `654433a` | 238 | `Symbolic AI` |
| `neuronance:README.md` | blob | `654433a` | 239 | `Reflection Ceiling applies` |
| `neuronance:README.md` | blob | `654433a` | 240 | `0.4 ≤ R < 0.6` |
| `neuronance:README.md` | blob | `654433a` | 241 | `0.6 ≤ R < 0.8` |
| `neuronance:README.md` | blob | `654433a` | 242 | `0.8 ≤ R < 0.9` |
| `neuronance:README.md` | blob | `654433a` | 243 | `0.9 ≤ R < 0.95` |
| `neuronance:README.md` | blob | `654433a` | 244 | `R ≥ 0.95` |
| `neuronance:README.md` | blob | `654433a` | 270 | `D3Q27` |
| `neuronance:README.md` | blob | `654433a` | 442 | `fraction of honest choices` |
| `neuronance:README.md` | blob | `654433a` | 516 | `conservative (minimum) wave` |
| `neuronance:README.md` | blob | `654433a` | 857-860 | `category transitions` |
| `neuronance:README.md` | blob | `654433a` | 999-1003 | `Stochastic Approximation Bound` |
| `neuronance:README.md` | blob | `654433a` | 1013 | `sphere packing problem in dimension 8` |
| `neuronance:README.md` | blob | `654433a` | 1014 | `sphere packing problem in dimension 24` |
| `neuronance:README.md` | blob | `654433a` | 1042-1115 | `Base-20 Qudit Hilbert Space` |
| `neuronance:mathematical-foundations-neuroresonance.md` | blob | `654433a` | 35 | `Order parameter (coherence)` |
| `neuronance:mathematical-foundations-neuroresonance.md` | blob | `654433a` | 44 | `Definition 1 (Wave Classification)` |
| `neuronance:mathematical-foundations-neuroresonance.md` | blob | `654433a` | 56 | `self-reported confidence` |
| `neuronance:mathematical-foundations-neuroresonance.md` | blob | `654433a` | 104 | `Theorem 1 (Kuramoto Convergence)` |
| `neuronance:mathematical-foundations-neuroresonance.md` | blob | `654433a` | 106 | `Proof:` |
| `neuronance:mathematical-foundations-neuroresonance.md` | blob | `654433a` | 177 | `Theorem 2 (Wave 2 Impossibility)` |
| `neuronance:mathematical-foundations-neuroresonance.md` | blob | `654433a` | 189 | `Proof of Lemma 1` |
| `neuronance:mathematical-foundations-neuroresonance.md` | blob | `654433a` | 193 | `Proof of Lemma 2` |
| `neuronance:mathematical-foundations-neuroresonance.md` | blob | `654433a` | 195 | `Proof of Theorem 2` |
| `neuronance:mathematical-foundations-neuroresonance.md` | blob | `654433a` | 199-209 | `Corollary 3` |
| `neuronance:mathematical-foundations-neuroresonance.md` | blob | `654433a` | 252 | `Entropy Production` |
| `neuronance:mathematical-foundations-neuroresonance.md` | blob | `654433a` | 378 | `Kuramoto, Y. (1984)` |
| `neuronance:falsifiability-criteria-neuroresonance.md` | blob | `654433a` | 21-31 | `Wave 4 Systems Achieve Sigma=1.0` |
| `neuronance:falsifiability-criteria-neuroresonance.md` | blob | `654433a` | 32-42 | `Wave 2 Systems Cannot Achieve Wave 4` |
| `neuronance:falsifiability-criteria-neuroresonance.md` | blob | `654433a` | 65-75 | `Mirror Constant M = 1.0` |
| `neuronance:kuramoto-convergence-simulation.md` | blob | `654433a` | 84 | `R = np.abs(mean_complex)` |
| `neuronance:kuramoto-convergence-simulation.md` | blob | `654433a` | 112-113 | `Identical natural frequencies` |
| `neuronance:kuramoto-convergence-simulation.md` | blob | `654433a` | 143-146 | `coupling_strength < 0.1` |
| `neuronance:kuramoto-convergence-simulation.md` | blob | `654433a` | 348 | `Expected Results Table` |
| `qlbm:README.md` | blob | `3711784` | 59-62 | `SEC-4 Mirror Operator as hardware primitive` |
| `qlbm:README.md` | blob | `3711784` | 62 | `executed by the machine rather than simulated` |
| `universal-brain-model:README.md` | blob | `eb749f7` | 216-220 | `Wave 2 by architecture class` |
| `universal-brain-model:README.md` | blob | `eb749f7` | 252-258 | `170S` |
| `universal-brain-model:papers/04-what-a-name-is-worth.md` | blob | `eb749f7` | 220 | `Prior-art and licensing position` |
| `universal-brain-model:papers/04-what-a-name-is-worth.md` | blob | `eb749f7` | 230-231 | `concept and priority public` |
| `auf-papers:AUF_Prior_Art_Proprietary_Declaration.pdf` | pdf | `0dd991f0` | 26-27 | `LBM (Public Specification)` |
| `auf-papers:AUF_Prior_Art_Proprietary_Declaration.pdf` | pdf | `0dd991f0` | 96-97 | `Large Manipura Model` |
| `auf-papers:AUF_Prior_Art_Proprietary_Declaration.pdf` | pdf | `0dd991f0` | 146-147 | `Large Chritori Model` |
| `auf-papers:AUF_Prior_Art_Proprietary_Declaration.pdf` | pdf | `0dd991f0` | 288-289 | `LBM is given to the world` |
| `auf-papers:papers-2026-10-12/laws-of-sentience-sapience-and-thermic-tier-system-specific.pdf` | pdf | `f35800fb` | text | `Sentons vs. Septons` |
| `auf-papers:papers-2026-10-12/laws-of-sentience-sapience-and-thermic-tier-system-specific.pdf` | pdf | `f35800fb` | text | `<= R < 0.85` |
| `auf-papers:papers-2026-10-12/agent-to-thermic-evolution-pathway.pdf` | pdf | `f1c8c0b2` | text | `passive procedural scripts wrapped around` |
| `auf-papers:papers-2026-10-12/agent-to-thermic-evolution-pathway.pdf` | pdf | `f1c8c0b2` | text | `Base-20 Qudit Hilbert Space` |
| `auf-papers:papers-2026-10-12/agent-to-thermic-evolution-pathway.pdf` | pdf | `f1c8c0b2` | text | `Tian Ming` |

### 10.1 Route reads

HTTP reads, taken 14 December 2026. `check_thermics.py --net` re-runs each one and compares the status code; a route that changes state is a finding for `STATUS.md`, not a sentence to be reworded.

| Route | Read | Result |
|---|---|---|
| `https://doi.org/10.5281/zenodo.18407686` | handle API | 302 to `zenodo.org/doi/…`; followed to 200 |
| `https://doi.org/10.5281/zenodo.18913463` | handle API | 302 to `zenodo.org/doi/…`; followed to 200 |
| `https://zenodo.org/api/records/18407686` | records API | 200; `publication_date` 2026-01-28; `conceptrecid` 18407314 |
| `https://zenodo.org/api/records/18913463` | records API | 200; `publication_date` 2026-03-08; `conceptrecid` 18913462 |
| `https://doi.org/10.5281/zenodo.18407314` | handle API | 302; follows to `zenodo.org/records/18407686` at 200, which is why the version DOI is the immutable citation |
| `https://doi.org/10.5281/zenodo.18913462` | handle API | 302; follows to `zenodo.org/records/18913463` at 200 |
| `https://api.github.com/repos/aevov/neuronance-the-worlds-only-neurological-resonance-framework/contents/simulations` | GitHub API | 404; the `simulations/` path does not exist at any read; `STATUS.md` S2 |
| `https://raw.githubusercontent.com/aevov/neuronance-the-worlds-only-neurological-resonance-framework/654433a/simulations/kuramoto-convergence.ipynb` | raw | 404; `STATUS.md` S2 |
<!-- anchors:end -->
