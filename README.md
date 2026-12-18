# do(causality)

**Causal circuits and causal graphs for robots**: exact answers to *"what happens if I do X?"*,
learned from data and checked against the truth.

**→ [narenvasant.github.io/do-causality](https://narenvasant.github.io/do-causality/)**

[![do(causality)](docs/assets/images/social.png)](https://narenvasant.github.io/do-causality/)

This site collects my work on causal reasoning in
[CRAM](https://github.com/cram2/cognitive_robot_abstract_machine), the cognitive robot abstract
machine: 49 merged pull requests, from exact `do()` queries on probabilistic circuits, to causal
graphs learned from data, to a benchmark of 37,670 runs with known truth, to robots that explain
why their plans failed. Every number on the site links to the pull request that measured it.

## What is in it

| page | what it shows |
|---|---|
| [The idea](https://narenvasant.github.io/do-causality/idea/) | seeing versus doing, and the three pieces that answer a causal question |
| [Causal circuits](https://narenvasant.github.io/do-causality/circuits/) | exact, tractable `do()` on probabilistic circuits, relational and layered |
| [Causal graphs](https://narenvasant.github.io/do-causality/graphs/) | learning the graph, choosing adjustment sets, hidden common causes |
| [Learners](https://narenvasant.github.io/do-causality/learners/) | ten learning algorithms, and which one to use for which data |
| [Benchmark](https://narenvasant.github.io/do-causality/benchmark/) | how the benchmark is built, the robustness results, real networks |
| [Robots](https://narenvasant.github.io/do-causality/robots/) | the Panda tower demo's causal identification and correction, the HSR pouring water and beer, Tracy picking from clutter, grasp diagnosis |

## Building it

```bash
python -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/mkdocs serve
```

The site is published by GitHub Actions on every push to `main`.

| tool | what it does |
|---|---|
| `tools/export_results.py` | reads the benchmark's run databases into `docs/assets/data/benchmark.json` |
| `tools/make_timeline.py` | writes the timeline from `tools/pull_requests.json` and GitHub |
| `tools/animations/scenes.py` | the explainer animations, rendered with [Manim](https://www.manim.community/) |
| `tools/video/do_causality_video.py` | the narrated overview video, made with [krrollywood](https://github.com/cram2/krrollywood): a Minto pyramid in its animated look, with the benchmark and the robots as exhibits |
| `tools/compress_videos.sh` | encodes the robot recordings for the web |
| `tools/make_diagrams.py` | the generated diagrams: graph kinds, the learner family, the Panda and pouring graphs |
| `tools/export_panda.py` | reads the Panda demo's recorded runs into `docs/assets/data/panda.json` |

The charts are drawn in the browser with [Vega-Lite](https://vega.github.io/vega-lite/) from
`benchmark.json`, with a colour palette checked for colour-vision deficiencies in light and dark mode.
