---
hide:
  - navigation
---

# Causal graphs

<p class="lead">The graph says what drives what. Learned from the robot's own data, it
picks the adjustment set of every causal query, and says when no honest answer exists.</p>

## Three answers, never a silent wrong one

[#845](https://github.com/cram2/cognitive_robot_abstract_machine/pull/845) added the
package `causal_structure`. A learned graph usually cannot orient every edge, so it
stands for several possible graphs (its *member graphs*). For a cause–effect question,
`AdjustmentSelector.identify` checks the adjustment criterion in **every** member graph
and returns one of three results:

<div class="grid cards" markdown>

-   :material-check-circle-outline: __Identified__

    ---

    One set is valid in every member graph. The best-supported one is used.

-   :material-arrow-expand-horizontal: __Partially identified__

    ---

    The member graphs disagree on the cause's parents. The answer is a **range**: the
    lowest and highest effect over the candidate sets
    ([#884](https://github.com/cram2/cognitive_robot_abstract_machine/pull/884),
    after Maathuis, Kalisch and Bühlmann's IDA).

-   :material-close-circle-outline: __Not identified__

    ---

    No set works, or no graph fits the data. The query is refused, and the error names
    the reason.

</div>

## Learning the graph

[#860](https://github.com/cram2/cognitive_robot_abstract_machine/pull/860) learns the
graph from the rows the circuit is fitted on, with what the data cannot supply given as
**domain knowledge**: tiers (nothing in a later tier causes something earlier), required
and forbidden edges, and deterministic copies, which would otherwise make the learner
delete real edges.

- The learned edges are stored as **causal relations in krrood's class diagram**, next
  to the structural ones, so the graph is about classes and their attributes
  ([#870](https://github.com/cram2/cognitive_robot_abstract_machine/pull/870)).
- EQL queries take their adjustment set from it
  ([#878](https://github.com/cram2/cognitive_robot_abstract_machine/pull/878)). A
  declared set that the graph finds invalid is refused, or **repaired**: keep what is
  right, add what is missing, drop only what is forbidden
  ([#895](https://github.com/cram2/cognitive_robot_abstract_machine/pull/895)).
- For relational data, a statistical test checks the circuit's own assumption that an
  object's attributes reach its parts only through the aggregation statistics
  ([#886](https://github.com/cram2/cognitive_robot_abstract_machine/pull/886)); where it
  fails, the learner adds the missing instance-to-part edges
  ([#906](https://github.com/cram2/cognitive_robot_abstract_machine/pull/906)).

Since then, ten learning algorithms in nineteen setups have joined the first, each in its
own pull request with full benchmark results. See [Learners](learners.md).

## Large equivalence classes, real networks

A benchmark on the bnlearn networks asia, sachs and child found two weak spots, and
[#918](https://github.com/cram2/cognitive_robot_abstract_machine/pull/918) fixed both:
graphs with more than 12 undirected edges were refused (sachs's true graph has 17, but
only 336 member graphs, now listed in 0.1 s), and PC learned poor graphs where GES found
the true one.

| network | examples | wrong edges, PC → GES | error before → after | PC + IDA | GES + IDA |
|---|---|---|---|---|---|
| Asia | 2,000 | 4.6 → 0.8 | 0.0255 → **0.0191** | 0.0349 | 0.0194 |
| Asia | 10,000 | 4.7 → 0.5 | 0.0191 → **0.0115** | 0.0283 | 0.0119 |
| Sachs | 2,000 | 13.3 → 1.1 | 0.0631 → **0.0456** | 0.0774 | 0.0516 |
| Sachs | 10,000 | 9.8 → 0.0 | 0.0598 → **0.0421** | 0.0617 | 0.0476 |
| Child | 2,000 | 11.8 → 4.2 | 0.0231 → **0.0220** | 0.0247 | 0.0238 |
| Child | 10,000 | 11.4 → 0.0 | 0.0182 → **0.0139** | 0.0162 | 0.0154 |

Error is the mean absolute error of \(P(y \mid do(x))\) against the truth, 90 runs per
version. **Lower than PC + IDA in all 9 settings, and lower than GES + IDA in 8 of 9**
(asia at 500 examples is the exception). On the 1,913 questions answered before, every
answer stayed identical.

## Hidden common causes

When a common cause of the cause and the effect is not recorded, an ordinary graph can
still name an adjustment set, and the circuit then computes the wrong number exactly.
[#1055](https://github.com/cram2/cognitive_robot_abstract_machine/pull/1055) ("Do()
plays Hide-n-Seek") adds graphs that allow it: FCI learns a *partial ancestral graph*,
whose edge marks say what is known and what is not.

<div class="diagram">
--8<-- "assets/diagrams/edge-marks.svg"
</div>

- The **generalized adjustment criterion** (Perković et al., 2018) works on those graphs,
  behind the same `identify` call. A refusal names its reason: an edge out of the cause
  may hide a confounder (`NOT_AMENABLE`), no eligible set is valid, a selection-bias
  edge, or a graph that is not ancestral.
- Where causal-learn's own routines never terminate (a diamond next to an unrelated edge;
  an undirected 4-cycle), cram uses its own d-separation and a chordality-checking search.
- FCI's graphs stay usable when its tests disagree, and adjustment sets are chosen **8×
  faster**, 0.94 s instead of about 7.8 s per question on alarm ([#1108](https://github.com/cram2/cognitive_robot_abstract_machine/pull/1108));
  a learned graph with a directed cycle is refused, not crashed on
  ([#1125](https://github.com/cram2/cognitive_robot_abstract_machine/pull/1125)).
- Its exactness is tested: possibly causal paths match a brute-force enumeration,
  visible edges agree with causal-learn's own check, and "some set is valid" holds
  exactly when the constructive set is valid. Against Tetrad and pcalg on real networks,
  see [Real networks](networks.md).
