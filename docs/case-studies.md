---
hide:
  - navigation
---

# Case studies

<p class="lead">The same machinery on three kinds of real questions: molecules and their
atoms, a robot picking from clutter, and scenes full of objects.</p>

## Molecules

Does the structure of a molecule cause it to be mutagenic? The CTU Mutagenesis dataset
has 188 molecules, each a collection of atoms and bonds, which a **relational causal
circuit** models together: the molecule's own attributes, and its atoms as exchangeable
parts ([#604](https://github.com/cram2/cognitive_robot_abstract_machine/pull/604)).

The cause and effect are declared in the query itself, on all 188 molecules, without
subsampling:

```python
query = a(MutagenesisMolecule)(
    indicator_1=confounder,           # adjust for the dataset's ind1 indicator
    branching_atom_count=cause,       # atoms with three or four bonds
    atoms=[a(MutagenesisAtom) for _ in range(2)],
    bonds=[a(MutagenesisBond) for _ in range(1)],
)
query.causes_effect(query.variable.mutagenic == True)
```

<div class="chart" data-chart="inline">
<script type="application/json">
{
  "x": "branching atoms",
  "x_title": "branching atoms in the molecule",
  "y_title": "P(mutagenic)",
  "y_domain": [0, 1],
  "series": ["seeing: P(mutagenic | count)", "doing: P(mutagenic | do(count)), adjusted for ind1"],
  "note": "All 188 molecules of CTU Mutagenesis; one point per branching-atom count that occurs.",
  "rows": [
    {"branching atoms": 7, "seeing: P(mutagenic | count)": 0.0, "doing: P(mutagenic | do(count)), adjusted for ind1": 0.0},
    {"branching atoms": 8, "seeing: P(mutagenic | count)": 0.3333, "doing: P(mutagenic | do(count)), adjusted for ind1": 0.3333},
    {"branching atoms": 9, "seeing: P(mutagenic | count)": 0.1667, "doing: P(mutagenic | do(count)), adjusted for ind1": 0.1667},
    {"branching atoms": 10, "seeing: P(mutagenic | count)": 0.1538, "doing: P(mutagenic | do(count)), adjusted for ind1": 0.1538},
    {"branching atoms": 11, "seeing: P(mutagenic | count)": 0.1429, "doing: P(mutagenic | do(count)), adjusted for ind1": 0.1429},
    {"branching atoms": 12, "seeing: P(mutagenic | count)": 0.4, "doing: P(mutagenic | do(count)), adjusted for ind1": 0.4},
    {"branching atoms": 13, "seeing: P(mutagenic | count)": 0.6875, "doing: P(mutagenic | do(count)), adjusted for ind1": 0.637},
    {"branching atoms": 14, "seeing: P(mutagenic | count)": 0.619, "doing: P(mutagenic | do(count)), adjusted for ind1": 0.6575},
    {"branching atoms": 15, "seeing: P(mutagenic | count)": 0.85, "doing: P(mutagenic | do(count)), adjusted for ind1": 0.8305},
    {"branching atoms": 16, "seeing: P(mutagenic | count)": 0.8333, "doing: P(mutagenic | do(count)), adjusted for ind1": 0.8493},
    {"branching atoms": 17, "seeing: P(mutagenic | count)": 1.0, "doing: P(mutagenic | do(count)), adjusted for ind1": 1.0},
    {"branching atoms": 18, "seeing: P(mutagenic | count)": 1.0, "doing: P(mutagenic | do(count)), adjusted for ind1": 1.0},
    {"branching atoms": 19, "seeing: P(mutagenic | count)": 1.0, "doing: P(mutagenic | do(count)), adjusted for ind1": 1.0},
    {"branching atoms": 20, "seeing: P(mutagenic | count)": 1.0, "doing: P(mutagenic | do(count)), adjusted for ind1": 1.0},
    {"branching atoms": 21, "seeing: P(mutagenic | count)": 1.0, "doing: P(mutagenic | do(count)), adjusted for ind1": 1.0},
    {"branching atoms": 22, "seeing: P(mutagenic | count)": 1.0, "doing: P(mutagenic | do(count)), adjusted for ind1": 1.0},
    {"branching atoms": 24, "seeing: P(mutagenic | count)": 1.0, "doing: P(mutagenic | do(count)), adjusted for ind1": 1.0},
    {"branching atoms": 25, "seeing: P(mutagenic | count)": 1.0, "doing: P(mutagenic | do(count)), adjusted for ind1": 1.0}
  ]
}
</script>
</div>

- The chance of a mutagenic molecule climbs from 0 at 7 branching atoms to 1 from 17
  on, and adjusting for `ind1` moves it only in the middle (13–16), where both kinds of
  molecule occur: the effect of the structure is largely its own, not `ind1`'s.
- The circuit passes the support-determinism check and the whole query runs in well
  under a minute.
- [#711](https://github.com/cram2/cognitive_robot_abstract_machine/pull/711) asks five
  more questions: each count of the molecule as a cause, whether `ind1` itself causes
  mutagenicity or only marks large molecules, and two questions whose effect is an
  *atom's* attribute, which only a model that keeps the atoms can answer at all.

## Picking from clutter, and cluttered scenes

On two generators with a known causal graph, a robot picking from clutter and scenes of
objects seen from several viewpoints, each causal question was answered three ways on
the same fitted relational circuit: with the **declared** adjustment set, the
**learned** one, and **none**. The score is the mean absolute error against the true
interventional probability
([#878](https://github.com/cram2/cognitive_robot_abstract_machine/pull/878)):

<div class="chart" data-chart="dots">
<script type="application/json">
{
 "series": [
  "declared set",
  "learned set",
  "no adjustment"
 ],
 "x_title": "error against the true interventional probability",
 "label_title": "Domain, examples",
 "zero": false,
 "step": 34,
 "note": "Mean absolute error, 3 samples each, on the same fitted relational circuit (#878).",
 "rows": [
  {
   "label": "clutter picking, 400",
   "series": "declared set",
   "value": 0.09
  },
  {
   "label": "clutter picking, 400",
   "series": "learned set",
   "value": 0.087
  },
  {
   "label": "clutter picking, 400",
   "series": "no adjustment",
   "value": 0.085
  },
  {
   "label": "clutter picking, 1,000",
   "series": "declared set",
   "value": 0.07
  },
  {
   "label": "clutter picking, 1,000",
   "series": "learned set",
   "value": 0.071
  },
  {
   "label": "clutter picking, 1,000",
   "series": "no adjustment",
   "value": 0.08
  },
  {
   "label": "cluttered scenes, 400",
   "series": "declared set",
   "value": 0.078
  },
  {
   "label": "cluttered scenes, 400",
   "series": "learned set",
   "value": 0.079
  },
  {
   "label": "cluttered scenes, 400",
   "series": "no adjustment",
   "value": 0.081
  },
  {
   "label": "cluttered scenes, 1,000",
   "series": "declared set",
   "value": 0.068
  },
  {
   "label": "cluttered scenes, 1,000",
   "series": "learned set",
   "value": 0.073
  },
  {
   "label": "cluttered scenes, 1,000",
   "series": "no adjustment",
   "value": 0.077
  }
 ]
}
</script>
</div>

- Where the graph is learned well, **the learned set matches a correct declaration**.
- Where a declaration is unnecessary or only a proxy, **the learned set is better**
  (0.028 against 0.035; 0.096 against 0.105).
- Where the PC algorithm misses a confounder, it is worse. That finding drove the next
  pull requests: [repairing](https://github.com/cram2/cognitive_robot_abstract_machine/pull/895)
  a declared set instead of replacing it, adding the
  [instance-to-part edges](https://github.com/cram2/cognitive_robot_abstract_machine/pull/906)
  the relational assumption misses, and the [benchmark](benchmark.md) that compares
  learners properly.
- Learning a graph takes 1–27 s per fit; choosing a set from it about 0.15 s per question.

## Real networks

On the bnlearn networks asia, sachs and child, the learned graph, the adjustment set and
the circuit together beat the textbook pipeline (PC + IDA) in 9 of 9 settings. See
[Causal graphs](graphs.md#large-equivalence-classes-real-networks) and
[Real networks](networks.md).
