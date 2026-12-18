---
hide:
  - navigation
---

# Learners

<p class="lead">No causal learner is right for every dataset: each rests on assumptions
about the data. CRAM now has twelve learning algorithms in twenty-two setups, every one
benchmarked on the same datasets, so the choice can follow the evidence.</p>

## Which learner for which data

<div class="diagram">
--8<-- "assets/diagrams/learner-map.svg"
</div>

Read the full comparison, cell by cell, in the [robustness matrix](results.md#the-robustness-matrix).

## The family

Three ways to learn a graph: test which variables are independent, search for the graph
with the best score, or fit the functions and test what is left over. Each learner needs
its kind of data and returns its kind of graph (blue badge);
[see the graph kinds side by side](graphs.md#one-truth-seven-kinds-of-graph).

<div class="diagram">
--8<-- "assets/diagrams/learner-family.svg"
</div>

In detail:

| learner | looks at | assumes | returns | added in |
|---|---|---|---|---|
| **PC** | independence tests: G² on levels; Fisher's z, KCI or RCIT on numbers | no hidden common cause | equivalence class (CPDAG) | [#860](https://github.com/cram2/cognitive_robot_abstract_machine/pull/860), [#1180](https://github.com/cram2/cognitive_robot_abstract_machine/pull/1180) |
| **FCI** | the same tests | hidden common causes allowed | partial ancestral graph | [#1055](https://github.com/cram2/cognitive_robot_abstract_machine/pull/1055), [#1180](https://github.com/cram2/cognitive_robot_abstract_machine/pull/1180) |
| **GES** | a score: BDeu on levels; BIC or the generalized score on numbers | no hidden common cause | equivalence class | [#918](https://github.com/cram2/cognitive_robot_abstract_machine/pull/918), [#1180](https://github.com/cram2/cognitive_robot_abstract_machine/pull/1180), [#1251](https://github.com/cram2/cognitive_robot_abstract_machine/pull/1251) |
| **GRaSP** | the same scores, searched over orders of the variables | no hidden common cause | equivalence class | [#1156](https://github.com/cram2/cognitive_robot_abstract_machine/pull/1156) |
| **BOSS** | the same scores, best order then backward phase | no hidden common cause | equivalence class | [#1172](https://github.com/cram2/cognitive_robot_abstract_machine/pull/1172) |
| **Exact search** | BIC, best graph found exactly (A\* or dynamic programming) | linear Gaussian, no hidden cause; up to ~15 variables | equivalence class | [#1189](https://github.com/cram2/cognitive_robot_abstract_machine/pull/1189) |
| **DGES** | BIC with a small constant added to each leftover variance | linear, no hidden cause; some variables may be exact functions of others | equivalence class | [#1261](https://github.com/cram2/cognitive_robot_abstract_machine/pull/1261) |
| **CD-NOD** | independence tests plus the regime as a context variable | data from several regimes | equivalence class with the regime's edges | [#1201](https://github.com/cram2/cognitive_robot_abstract_machine/pull/1201) |
| **Sparse mechanism shift** | independence tests on the pooled rows, then the graphs whose mechanisms change least often between regimes | data from several regimes, few changed mechanisms | equivalence class narrowed by the changes | [#1265](https://github.com/cram2/cognitive_robot_abstract_machine/pull/1265) |
| **DirectLiNGAM** | independence of regression residuals | linear, non-Gaussian noise, no hidden cause | one fully directed graph | [#1213](https://github.com/cram2/cognitive_robot_abstract_machine/pull/1213) |
| **RCD** | residual independence, repeated | linear, non-Gaussian; hidden common causes allowed | mixed graph with bidirected edges | [#1232](https://github.com/cram2/cognitive_robot_abstract_machine/pull/1232) |
| **CAM-UV** | additive spline regressions and kernel independence tests | nonlinear additive; hidden variables allowed | mixed graph with bidirected edges | [#1244](https://github.com/cram2/cognitive_robot_abstract_machine/pull/1244) |

Every learner hands back its graph in the same form, so the same identification step and
the same causal circuit sit behind all of them. A learner that cannot use the knowledge it
is given (tiers, required or forbidden edges) says so instead of ignoring it, and a
score-based search whose graph breaks the given tiers is refused rather than trusted.

## What each one showed

<div class="grid cards" markdown>

-   __PC__ · [#1128](https://github.com/cram2/cognitive_robot_abstract_machine/pull/1128)

    ---

    The first baseline, and still the one with the best adjacencies on discrete data
    where its assumptions hold (adjacency F1 0.98 on noisy-or at 4,000 rows). It never
    refuses tiers, since its search obeys them.

-   __GRaSP__ · [#1156](https://github.com/cram2/cognitive_robot_abstract_machine/pull/1156)

    ---

    On noisy-or data its graph keeps improving with rows (SHD 10.8 → 6.0 → 4.0) where
    GES's stalls (10.8 → 8.1 → 9.1), and its adjustment sets stop doing worse than no
    adjustment (error 0.02 against 0.09).

-   __BOSS__ · [#1172](https://github.com/cram2/cognitive_robot_abstract_machine/pull/1172)

    ---

    The best of the score-based searches: SHD falls with rows like PC's (9.3 → 5.6 →
    2.2), and on categorical data it is the best of all four at 4,000 rows (SHD 2.7).

-   __Learners on numbers__ · [#1180](https://github.com/cram2/cognitive_robot_abstract_machine/pull/1180)

    ---

    Where their assumptions hold, every learner on numbers beats its discretized
    version: BOSS's SHD drops from 10.8 to 2.2. BIC is fast: under 0.1 s per run against
    15–20 s with BDeu.

-   __Exact search__ · [#1189](https://github.com/cram2/cognitive_robot_abstract_machine/pull/1189)

    ---

    The same BIC searched exactly gives a clearly better graph than every greedy search.
    Up to 10 variables it costs under a second; at 15, minutes.

-   __CD-NOD__ · [#1201](https://github.com/cram2/cognitive_robot_abstract_machine/pull/1201)

    ---

    Finds the regime's edges: in spot checks, exactly the changed mechanisms became the
    regime's children. With one or two changed mechanisms out of 6–10, it is level with
    PC on the pooled rows.

-   __DirectLiNGAM__ · [#1213](https://github.com/cram2/cognitive_robot_abstract_machine/pull/1213)

    ---

    On linear non-Gaussian data it finds nearly every direction (arrowhead F1 0.95–1.00)
    and gives a valid adjustment set for 98–100% of questions, against at most 58% for
    any other learner, in 0.04–0.42 s.

-   __RCD__ · [#1232](https://github.com/cram2/cognitive_robot_abstract_machine/pull/1232)

    ---

    With hidden causes and without its normality test, it leads on edges and valid
    answers, and gives an invalid set far less often than FCI, PC and DirectLiNGAM
    (5–8% against 15–25%). With the default test it refuses too often.

-   __CAM-UV__ · [#1244](https://github.com/cram2/cognitive_robot_abstract_machine/pull/1244)

    ---

    On nonlinear data with hidden causes it finds the edges best (adjacency F1 0.78–0.93,
    arrowhead F1 0.59–0.77) and gives fewer invalid sets than PC, GES, FCI and
    DirectLiNGAM. Its wrong answers fall from 26% at 250 rows to 7% at 4,000.

-   __Generalized score__ · [#1251](https://github.com/cram2/cognitive_robot_abstract_machine/pull/1251)

    ---

    A score for nonlinear data, with cram's own greedy equivalence search. On nonlinear
    data it finds edges better than GES and BOSS with BIC (adjacency F1 0.81 against
    0.65–0.70) and ties PC (kernel), with the highest arrowhead F1 (0.49). causal-learn's
    version oriented no edge, a bug fixed by writing the score anew.

-   __DGES__ · [#1261](https://github.com/cram2/cognitive_robot_abstract_machine/pull/1261)

    ---

    Greedy equivalence search for data where some variables are exact functions of others.
    It is no better than plain GES there, while PC with Fisher's z fails on up to two thirds
    of such linear datasets. See [exact relations](results.md#data-with-exact-relations).

-   __Sparse mechanism shift__ · [#1265](https://github.com/cram2/cognitive_robot_abstract_machine/pull/1265)

    ---

    For data from several regimes: of the graphs that fit the pooled rows, it keeps those
    whose mechanisms change least often between regimes. It orients more edges than PC on
    the pooled rows and CD-NOD. See [regimes](results.md#data-from-several-regimes).

-   __FCI__ · [#1138](https://github.com/cram2/cognitive_robot_abstract_machine/pull/1138)

    ---

    Against six reference implementations from Tetrad and pcalg on real networks with
    hidden nodes: the best adjacencies on asia, sachs and child, and the fastest. See
    [Real networks](networks.md).

</div>
