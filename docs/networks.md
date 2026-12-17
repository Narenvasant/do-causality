# Real networks

<p class="lead">Random graphs control every factor; real networks test whether it holds
up. On the bnlearn networks with nodes hidden, cram's FCI was compared with the reference
implementations in Tetrad (Java) and pcalg (R): same data, same discretization, same
G² test, same scoring
(<a href="https://github.com/cram2/cognitive_robot_abstract_machine/pull/1138">#1138</a>).</p>

## Finding the edges

<div class="chart" data-chart="networks" data-metric="adjacency_f1"></div>

**cram's FCI has the best adjacency F1 on all three networks**: 0.88 on asia, 0.96 on
sachs and 0.93 on child, against at most 0.86, 0.91 and 0.89 for the six references.

## Orienting them

<div class="chart" data-chart="networks" data-metric="arrowhead_f1"></div>

Directions are closer: Tetrad orients more arrowheads correctly on sachs, cram's FCI on
child. Confidently wrong adjustment sets stay at or below about a quarter of the
questions for every implementation.

## Speed

Median learning time in seconds over the 10 runs of each cell, start-up of each program
included, since that is what a user pays when calling it:

| learner | asia 1k | asia 20k | sachs 1k | sachs 20k | child 1k | child 20k |
|---|---|---|---|---|---|---|
| **cram FCI** (Python) | **0.0** | **0.2** | **0.2** | **0.5** | **0.4** | **2.8** |
| Tetrad FCI (Java) | 2.6 | 2.3 | 1.8 | 3.2 | 1.9 | 5.8 |
| Tetrad RFCI | 2.4 | 2.6 | 1.9 | 3.1 | 2.0 | 4.8 |
| Tetrad GFCI | 2.4 | 2.5 | 1.9 | 3.5 | 2.5 | 7.7 |
| Tetrad GRaSP-FCI | 2.4 | 2.5 | 1.9 | 3.1 | 1.8 | 4.1 |
| pcalg FCI (R) | 1.3 | 2.1 | 1.6 | 43.7 | 2.2 | 121 |
| pcalg RFCI | 1.3 | 1.8 | 1.5 | 38.3 | 2.0 | 112 |

On child with 20,000 rows cram's FCI is about 2× faster than Tetrad and about 40× faster
than pcalg. Tetrad's times include about 2 s of JVM start-up, pcalg's about 1.3 s of R
start-up.

!!! info "Honest limits"
    On **insurance** and **alarm**, FCI at 1,000 rows hit the 30-minute limit for every
    implementation, cram's included. Those runs are counted as timed out, not dropped.

## Answers on real networks

Before the benchmark existed, the same networks drove the switch from PC to GES for
learning the graph ([#918](https://github.com/cram2/cognitive_robot_abstract_machine/pull/918)):
with the learned graph, the adjustment set and the circuit, the error of
\(P(y \mid do(x))\) was **lower than PC + IDA in 9 of 9 settings** and lower than
GES + IDA in 8 of 9. See [Causal graphs](graphs.md#large-equivalence-classes-real-networks).
