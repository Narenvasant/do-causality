---
hide:
  - navigation
---

# About

<p class="lead">I am <strong>Naren Vasantakumaar</strong>, a researcher at the
<a href="https://ai.uni-bremen.de/team/naren_vasantakumaar">AICOR Institute for Artificial
Intelligence</a> at the University of Bremen, working on knowledge representation and
reasoning for robots.</p>

This site collects my work on **causal reasoning for robots** in
[CRAM](https://github.com/cram2/cognitive_robot_abstract_machine), the cognitive robot
abstract machine: causal circuits, causal graphs learned from data, the benchmark that
checks them, and the failure diagnosis that puts them to work on real plans.

The causal work is part of **krrood-probabilistic-models**, CRAM's package for
probabilistic circuits, written by Tom Schierenbeck and contributors. Its visual tour is
[Probabilistic models in CRAM](https://narenvasant.github.io/probabilistic-models/).

## What I can help with

<div class="grid cards" markdown>

-   :material-help-circle-outline: __Causal questions on your data__

    ---

    Which of these settings actually causes the failures? What happens if we change it?
    Exact interventional answers, with the adjustment set derived and checked.

-   :material-source-branch-check: __Choosing a causal learner__

    ---

    Which structure learner fits your data, and how far to trust its graph: a benchmark
    with known truth, paired statistics and every run counted.

-   :material-robot-confused-outline: __Explaining robot failures__

    ---

    Trace a failed plan to the step that caused it and the variables that decide the
    outcome, and confirm it by experiment in simulation.

-   :material-code-tags-check: __Reviewed, tested software__

    ---

    Every piece here went through code review into an open-source framework, with tests,
    documentation and reproducible experiments.

</div>

## Get in touch

- GitHub: [@Narenvasant](https://github.com/Narenvasant)
- Institute page: [ai.uni-bremen.de/team/naren_vasantakumaar](https://ai.uni-bremen.de/team/naren_vasantakumaar)

## About this site

- Every number on it comes from a merged, reviewed pull request in CRAM, linked where it
  is used. Nothing here is from unpublished work.
- The benchmark charts are drawn from the run databases by
  [`tools/export_results.py`](https://github.com/Narenvasant/do-causality/blob/main/tools/export_results.py);
  the timeline from GitHub by
  [`tools/make_timeline.py`](https://github.com/Narenvasant/do-causality/blob/main/tools/make_timeline.py);
  the animations with [Manim](https://www.manim.community/) by
  [`tools/animations`](https://github.com/Narenvasant/do-causality/tree/main/tools/animations);
  the narrated overview with [krrollywood](https://github.com/cram2/krrollywood), CRAM's
  video tool, by
  [`tools/video`](https://github.com/Narenvasant/do-causality/tree/main/tools/video).
- It is updated as new pull requests merge.
