---
title: Home
hide:
  - navigation
  - toc
---

<div class="hero" markdown>

# do(causality)

Robots that know what their actions **cause**, not only what tends to happen next to them.
Exact causal answers from probabilistic circuits, causal graphs learned from data, and
a benchmark that checks every step against the truth.

[See the results](results.md){ .md-button .md-button--primary }
[How it works](idea.md){ .md-button }
[Watch the robots](robots.md){ .md-button }

</div>

<div class="stats">
  <div class="stat"><span class="value">48</span><span class="label">reviewed pull requests merged into CRAM</span></div>
  <div class="stat"><span class="value">37,510</span><span class="label">benchmark runs with known truth</span></div>
  <div class="stat"><span class="value">27</span><span class="label">learner setups compared on the same datasets</span></div>
  <div class="stat"><span class="value">0</span><span class="label">runs dropped: every refusal and timeout is counted</span></div>
  <div class="stat"><span class="value">exact</span><span class="label">P(y | do(x)) from one pass through a circuit</span></div>
</div>

!!! tip "Part of a bigger package"
    The causal circuits and causal structure live in **krrood-probabilistic-models**, CRAM's
    package for probabilistic circuits. Take its visual tour:
    [Probabilistic models in CRAM](https://narenvasant.github.io/probabilistic-models/).

## The work in a few minutes

<figure markdown>
<div class="video"><video controls preload="metadata" playsinline poster="assets/videos/do_causality_overview.jpg"><source src="assets/videos/do_causality_overview.mp4" type="video/mp4"></video></div>
<figcaption>A narrated, subtitled overview, made with <a href="https://github.com/cram2/krrollywood">krrollywood</a>: the question, the answer, and the evidence under it, from the benchmark's numbers to the robots.</figcaption>
</figure>

## The idea in one picture

<div class="diagram">
--8<-- "assets/diagrams/pipeline.svg"
</div>

A robot that only *watches* learns that heavy-handed grasps go with failed picks. A robot
that understands *causes* asks the real question: **if I squeeze harder, will this pick
succeed?** Answering it needs three things, and this work builds all three into
[CRAM](https://github.com/cram2/cognitive_robot_abstract_machine), the cognitive robot
abstract machine:

1. **A causal graph**, learned from the robot's own data, that says what drives what.
2. **An identification step** that reads the graph and picks what to adjust for, or
   refuses, with a reason, when no honest answer exists.
3. **A causal circuit** that computes the interventional probability *exactly*, in time
   linear in its size.

<figure markdown>
<div class="video"><video controls preload="metadata" playsinline poster="assets/videos/seeing_vs_doing.jpg"><source src="assets/videos/seeing_vs_doing.mp4" type="video/mp4"></video></div>
<figcaption>Seeing versus doing in half a minute: why "the robot did X and Y happened" is not the same as "X causes Y".</figcaption>
</figure>

## What is in it

<div class="grid cards" markdown>

-   :material-graph-outline:{ .lg .middle } __Causal circuits__

    ---

    Exact `do()` on probabilistic circuits, for flat tables, relational scenes with
    objects and parts, and layered circuits; asked through CRAM's entity query language.

    [:octicons-arrow-right-24: Causal circuits](circuits.md)

-   :material-source-branch:{ .lg .middle } __Causal graphs__

    ---

    Learn the graph from data, pick a valid adjustment set, answer partly identified
    effects with a range, and allow hidden common causes.

    [:octicons-arrow-right-24: Causal graphs](graphs.md)

-   :material-chart-box-outline:{ .lg .middle } __Robustness benchmark__

    ---

    11 learning algorithms in 21 setups, against 6 reference implementations, on
    random graphs and real networks. The same datasets for every learner, every run counted.

    [:octicons-arrow-right-24: Results](results.md)

-   :material-robot-industrial:{ .lg .middle } __Robots__

    ---

    A Panda that finds why a cube slipped and stacks it on the retry, an HSR pouring
    water and beer, and plans traced back to the step that made them fail.

    [:octicons-arrow-right-24: Robots](robots.md)

</div>

## Highlights

<div class="grid cards" markdown>

-   __Best on real networks__

    ---

    On the bnlearn networks asia, sachs and child with hidden nodes, cram's FCI finds
    the true adjacencies better than Tetrad's and pcalg's FCI, RFCI, GFCI and GRaSP-FCI,
    and is the fastest of them, start-up included.
    [#1138](https://github.com/cram2/cognitive_robot_abstract_machine/pull/1138)

-   __Lower error than the standard method__

    ---

    Learned graph + adjustment + circuit beats PC + IDA, the textbook pipeline, in 9 of
    9 network settings, and GES + IDA in 8 of 9.
    [#918](https://github.com/cram2/cognitive_robot_abstract_machine/pull/918)

-   __It knows when not to answer__

    ---

    An effect the data cannot identify is refused with the reason, or answered as a
    range of candidates: never a confident wrong number from a broken circuit.
    [#845](https://github.com/cram2/cognitive_robot_abstract_machine/pull/845),
    [#884](https://github.com/cram2/cognitive_robot_abstract_machine/pull/884),
    [#1055](https://github.com/cram2/cognitive_robot_abstract_machine/pull/1055)

-   __The right learner for the data__

    ---

    On linear non-Gaussian data DirectLiNGAM answers 99% of cause–effect questions with
    a valid adjustment set; on nonlinear data CAM-UV finds the best edges. The map of
    which learner to use comes straight from the benchmark.
    [Learners](learners.md)

</div>

## See it run

<div class="video-grid" markdown>

<figure markdown>
<div class="video"><video controls preload="metadata" playsinline poster="assets/videos/panda_updated_iteration.jpg"><source src="assets/videos/panda_updated_iteration.mp4" type="video/mp4"></video></div>
<figcaption><strong>Panda, stacking a tower.</strong> A cube slips; the causal circuit fitted on the successful attempts names the parameter to blame and its corrected value; the retry stacks.</figcaption>
</figure>

<figure markdown>
<div class="video"><video controls preload="metadata" playsinline poster="assets/videos/pour_beer_stop_at_rim.jpg"><source src="assets/videos/pour_beer_stop_at_rim.mp4" type="video/mp4"></video></div>
<figcaption><strong>HSR, pouring a Weißbier.</strong> A CRAM pour plan in MuJoCo, beer and foam as Isaac Sim fluids; the robot stops before the head spills.</figcaption>
</figure>

<figure markdown>
<div class="video"><video controls preload="metadata" playsinline poster="assets/videos/tracy_causal_diagnosis.jpg"><source src="assets/videos/tracy_causal_diagnosis.mp4" type="video/mp4"></video></div>
<figcaption><strong>Tracy, picking from clutter.</strong> Causal answers from 300 recorded picks, live while it works, and a step-by-step diagnosis when a pick fails.</figcaption>
</figure>

<figure markdown>
<div class="video"><video controls preload="metadata" playsinline poster="assets/videos/pour_wet_cup_slips.jpg"><source src="assets/videos/pour_wet_cup_slips.mp4" type="video/mp4"></video></div>
<figcaption><strong>HSR, a wet cup.</strong> The cup slips out mid-pour; the diagnosis names the grasp step and every declared cause with its value.</figcaption>
</figure>

</div>

[More robots: stacking, pouring, picking and grasping](robots.md){ .md-button }
