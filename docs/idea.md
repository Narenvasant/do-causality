---
hide:
  - navigation
---

# The idea

<p class="lead">A robot learns from what it has done. But "every time I squeezed hard the
pick failed" does not mean squeezing hard makes picks fail: maybe it squeezed hard
exactly when the shelf was crowded, and the crowding made the picks fail. To decide what
to do next, the robot has to separate the two.</p>

## Seeing is not doing

<div class="diagram">
--8<-- "assets/diagrams/seeing-doing.svg"
</div>

- **Seeing** asks how often a pick succeeded *among the picks where* the grip was firm.
  Those picks also differ in clutter, so the answer mixes both effects.
- **Doing** asks what happens if the robot *sets* the grip itself, whatever the clutter.
  In the graph that cuts the arrow from clutter into grip. Judea Pearl writes it as
  \(P(y \mid do(x))\).
- When the confounder \(Z\) is recorded, the effect can still be computed from the data
  the robot already has, by **adjusting** for it:

\[
P(y \mid do(x)) \;=\; \sum_z P(y \mid x, z)\, P(z)
\]

The sum runs over every value of the adjustment set \(Z\). Which variables belong in
\(Z\) is the hard part: leave out a confounder and the answer is biased; put in a
mediator or a collider and it is biased too.

## Three questions, three pieces

| question | piece | where |
|---|---|---|
| What causes what? | a **causal graph**, learned from the data | [Causal graphs](graphs.md), [Learners](learners.md) |
| What must I adjust for, and can I answer at all? | **identification**: the adjustment criterion in the graph | [Causal graphs](graphs.md) |
| What is the number? | a **causal circuit** that sums exactly | [Causal circuits](circuits.md) |

<div class="diagram">
--8<-- "assets/diagrams/pipeline.svg"
</div>

## Why circuits

A probabilistic circuit is a learned probability distribution that answers marginal and
conditional questions *exactly*, in one pass whose cost is linear in its size: no
sampling, no approximation. Most causal libraries estimate \(P(y \mid do(x))\) with a
regression or by sampling. A circuit that keeps every value of the cause in its own
branch (it is *support-deterministic* in the cause) can instead build the interventional
distribution as a new circuit, and answer any question about the effect from it.

## Why learn the graph

Somebody has to write down what to adjust for. In a robot with dozens of variables,
objects and parts, that is easy to get wrong and impossible to check by hand. Learning
the graph from the same data the circuit is fitted on turns the adjustment set from a
guess into something the system derives and checks, and lets it say *I cannot answer
this* when the data leave the effect open.

## Why a benchmark

Every learner rests on assumptions: discrete or linear data, Gaussian or not, no hidden
common cause. The question a user has is: **which one should I trust on my data?** The
[benchmark](benchmark.md) answers it on 34,270 runs where the true graph and the true
effects are known, with every learner on the same datasets.

<figure markdown>
<div class="video"><video controls preload="metadata" playsinline poster="../assets/videos/data_to_answer.jpg"><source src="../assets/videos/data_to_answer.mp4" type="video/mp4"></video></div>
<figcaption>From rows of data to an answer: learn the graph, find the adjustment set, sum the circuit.</figcaption>
</figure>
