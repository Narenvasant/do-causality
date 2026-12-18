# How the benchmark is built

<p class="lead">A causal learner is only as good as the answers it leads to. The benchmark
(<a href="https://github.com/cram2/cognitive_robot_abstract_machine/pull/1128">#1128</a>)
draws datasets whose true graph and true effects are known, runs every learner on the
same ones, and scores the graph, the adjustment sets and the final numbers.</p>

<div class="diagram">
--8<-- "assets/diagrams/benchmark-flow.svg"
</div>

<figure markdown>
<div class="video"><video controls preload="metadata" playsinline poster="../assets/videos/benchmark.jpg"><source src="../assets/videos/benchmark.mp4" type="video/mp4"></video></div>
<figcaption>One benchmark run: draw a true graph, hide a node, learn from its data, and score the learned graph against the truth.</figcaption>
</figure>

## The datasets

<div class="grid cards" markdown>

-   __Random graphs__

    ---

    6, 10 or 15 nodes; 250, 1,000 or 4,000 rows; 10 seeds per cell. Five mechanisms:
    **noisy-or** and **categorical** (discrete), **linear Gaussian**, **linear
    non-Gaussian** and **nonlinear additive** (continuous). 0, 1 or 2 nodes hidden.

-   __Real networks__

    ---

    The bnlearn networks **asia, sachs, child, insurance and alarm** (Scutari, 2010),
    downloaded when first used, with 1 or 2 nodes hidden; 1,000, 5,000 or 20,000 rows,
    5 seeds. True effects are exact where they can be enumerated.

-   __Tiers__

    ---

    Every dataset runs twice: with no knowledge, and with **tiers** cut along the true
    causal order, the kind of knowledge a robot engineer can usually write down.

-   __Regimes__

    ---

    For CD-NOD and sparse mechanism shift, datasets recorded under several regimes,
    where one or two mechanisms change between them.

-   __Exact relations__

    ---

    For DGES, random graphs where none, one or two variables are exact functions of their
    parents, with no noise of their own.

</div>

Continuous columns are scaled to unit variance, and how much the variable order leaks
through the variances is reported (var- and R²-sortability, Reisach et al. 2021, 2023),
so a learner cannot win by reading the order off the scale.

## What is measured

| measure | what it says | better |
|---|---|---|
| **Adjacency F1** | found the true edges, and few false ones | higher |
| **Arrowhead F1** | got the edge directions right | higher |
| **SHD** | number of wrong edge marks against the graph the learner *can* identify | lower |
| **Valid answers** | share of cause–effect pairs given an adjustment set that is valid in the *true* graph, hidden nodes included | higher |
| **Wrong answers** | share given a set that is *not* valid: the confidently wrong case | lower |
| **Range / refused** | share answered as a range of candidates, or refused | — |
| **Interventional error** | mean absolute error of \(P(y \mid do(x))\) with the learned set, the true (oracle) set and no set | lower |
| **Seconds** | learning time, start-up included | lower |

## Fair by construction

- **Same datasets for every learner.** Datasets are seeded with `ComparableSeedSequence`,
  so a learner added months later runs on exactly the datasets of the first ones, and
  comparisons are **paired**.
- **Statistics.** Wilcoxon signed-rank tests for two learners, Friedman for more
  (Demšar, 2006), Holm-corrected over all tests of a table.
- **Nothing dropped.** Each run is its own process with a time and memory limit. A run
  that refuses (say, its graph breaks the tiers) is counted as refused, a run that hits
  the limit as timed out, and a crash as failed. Of 37,670 runs, 32,903 finished, 4,081
  were refused, 472 timed out and 214 failed, all of them PC with Fisher's z on
  [data with exact relations](results.md#data-with-exact-relations).
- **Assumptions recorded.** Every row records whether the learner's assumptions hold for
  its dataset, so results can be read where they should hold and where they should not.
- **Reproducible.** Runs are stored in an SQLite database through CRAM's ORM, grids are
  generated with EQL, and `python -m experiments.causal_structure_learning.runner run
  --grid FULL` reruns any of it.
