# Robustness results

<p class="lead">How well does each learner do on each kind of data, with and without
hidden causes? Every chart below is drawn from the same 37,670 runs; hover any mark for
its numbers, or open "Show the numbers" under a chart for the table.</p>

## The robustness matrix

Each row is a learner, each column a kind of data, without or with hidden common causes.
A dashed outline marks the cells where the learner's own assumptions hold: there it
should do well; elsewhere the matrix shows how gracefully it degrades.

<div class="chart" data-chart="matrix" data-metric="adjacency_f1"></div>

!!! note "Read PC (KCI) and GES (generalized score) with care"
    Both cost cubically in the rows, so they run only on 250 rows, where every learner does
    worse; the other rows average 250 to 4,000 rows. Compared on the same 250-row datasets,
    GES with the generalized score finds the edges of nonlinear data best together with PC
    (KCI) ([#1251](https://github.com/cram2/cognitive_robot_abstract_machine/pull/1251)).

What it shows:

- **Each learner is best where its assumptions hold.** DirectLiNGAM is near perfect on
  linear non-Gaussian data and behind on everything else; exact search leads on linear
  Gaussian data; CAM-UV leads on nonlinear data.
- **Hidden causes cost almost every learner.** Valid answers fall in 71 of 76
  learner–data pairs once one or two causes are hidden, and correct directions in 67.
- **Finding edges is easier than orienting them.** Adjacency F1 is above arrowhead F1 in
  all 152 cells; directions and valid answers are what separate the learners.

## Answers, not only graphs

What a robot needs is the right adjustment set for its question. For every cause–effect
pair, the learned graph's answer is one of: a set that is **valid** in the true graph, a
set that is **invalid** (confidently wrong), a **range** of candidates, or a **refusal**.

### Linear non-Gaussian data, no hidden cause

<div class="chart" data-chart="outcomes" data-mechanism="linear non-Gaussian" data-hidden="none hidden"
     data-learners="DirectLiNGAM;Exact search (BIC);BOSS (BIC);GES (BIC);PC (Fisher z);FCI (Fisher z);RCD (no normality test);CAM-UV"></div>

DirectLiNGAM can orient every edge on this data, so it answers almost every question,
and validly. The equivalence-class learners answer many questions only as a range.

### Nonlinear additive data, 1–2 hidden causes

<div class="chart" data-chart="outcomes" data-mechanism="nonlinear additive" data-hidden="1–2 hidden"
     data-learners="CAM-UV;RCD;FCI (RCIT);FCI (Fisher z);PC (RCIT);GES (BIC);BOSS (BIC);DirectLiNGAM"></div>

The hardest setting: no learner answers more than about a third of the questions
validly, so the difference is in the orange, how often a learner is **confidently
wrong**. RCD is wrong least often (3–6%), mostly because it refuses; CAM-UV gives as many
valid answers as any learner built for hidden causes (29%) and is wrong on 15%;
DirectLiNGAM, which assumes no hidden cause, is wrong most often (36%).

## More data, better graphs?

A learner whose assumptions hold should improve with more rows. Not all of them do.

<div class="chart" data-chart="curves" data-mechanism="noisy-or" data-metric="shd"
     data-learners="PC (G²);BOSS (BDeu);GRaSP (BDeu);GES (BDeu)"></div>

On noisy-or data, PC and BOSS keep improving with rows; GES's graph stalls
([#1156](https://github.com/cram2/cognitive_robot_abstract_machine/pull/1156),
[#1172](https://github.com/cram2/cognitive_robot_abstract_machine/pull/1172)).

<div class="chart" data-chart="curves" data-mechanism="linear Gaussian" data-metric="shd"
     data-learners="Exact search (BIC);BOSS (BIC);GES (BIC);PC (Fisher z)"></div>

On linear Gaussian data, the exact search finds the best BIC graph and BOSS comes closest
([#1189](https://github.com/cram2/cognitive_robot_abstract_machine/pull/1189)).

## Does the learned graph give the right number?

The final test: the error of \(P(y \mid do(x))\) on discrete data, where the truth is
exact. The learned adjustment set is compared with the *true* (oracle) set and with no
adjustment at all.

<div class="chart" data-chart="errors" data-mechanism="noisy-or"
     data-learners="PC (G²);BOSS (BDeu);GRaSP (BDeu);GES (BDeu)"></div>

With PC's and GRaSP's graphs the learned set is about as good as the true one (error
0.013 and 0.018 against 0.014). BOSS's is closer to not adjusting (0.041 against 0.049),
and GES's is worse than not adjusting at all (0.090). A low SHD alone does not promise a good answer: BOSS and PC have nearly the same SHD here.

## Knowledge that is used, not ignored

Tiers say that nothing later in a causal order causes something earlier. PC's search
obeys them. A score-based search may return a graph that breaks them; that run is
then **refused** rather than its graph trusted.

<div class="chart" data-chart="tiers"
     data-learners="PC (G²);BOSS (BDeu);GRaSP (BDeu);GES (BDeu);BOSS (BIC);GRaSP (BIC);GES (BIC)"></div>

## Speed

<div class="chart" data-chart="speed" data-nodes="10"></div>

At 10 nodes the learners on numbers with Fisher's z or BIC take under a tenth of a
second, and the exact search a quarter of a second. The BDeu score takes 1–3 s (causal-learn
counts with pandas), the kernel tests about 3 s, RCD without its normality test about
6 s and CAM-UV about 12 s: the reach of the kernel- and regression-based learners costs
time.

## Data from several regimes

Two learners take the regime a row was recorded in as a context variable.
CD-NOD ([#1201](https://github.com/cram2/cognitive_robot_abstract_machine/pull/1201))
marks the variables whose mechanism changes with edges from the regime. Sparse
mechanism shift ([#1265](https://github.com/cram2/cognitive_robot_abstract_machine/pull/1265))
keeps, of the equivalence class of the pooled rows, the graphs whose mechanisms change
least often between two regimes. Scored on the same nodes and pairs as PC on the pooled
rows:

<div class="chart" data-chart="dots">
<script type="application/json">
{
 "series": [
  "Sparse mechanism shift",
  "CD-NOD",
  "PC on the pooled rows"
 ],
 "x_title": "wrong edge marks (SHD, lower is better)",
 "label_title": "Data, knowledge",
 "digits": 2,
 "tooltip_format": ".2f",
 "offset": true,
 "step": 34,
 "note": "Regime datasets, 6 and 10 nodes, all row counts; all three scored on the same nodes and pairs (#1201, #1265), over their finished runs. Adjacency F1 is 0.94–0.96 for each.",
 "rows": [
  {
   "label": "categorical, no tiers",
   "series": "Sparse mechanism shift",
   "value": 6.487
  },
  {
   "label": "categorical, no tiers",
   "series": "CD-NOD",
   "value": 7.15
  },
  {
   "label": "categorical, no tiers",
   "series": "PC on the pooled rows",
   "value": 7.675
  },
  {
   "label": "categorical, tiers",
   "series": "Sparse mechanism shift",
   "value": 2.55
  },
  {
   "label": "categorical, tiers",
   "series": "CD-NOD",
   "value": 2.641
  },
  {
   "label": "categorical, tiers",
   "series": "PC on the pooled rows",
   "value": 2.8
  },
  {
   "label": "noisy-or, no tiers",
   "series": "Sparse mechanism shift",
   "value": 3.909
  },
  {
   "label": "noisy-or, no tiers",
   "series": "CD-NOD",
   "value": 4.075
  },
  {
   "label": "noisy-or, no tiers",
   "series": "PC on the pooled rows",
   "value": 4.15
  },
  {
   "label": "noisy-or, tiers",
   "series": "Sparse mechanism shift",
   "value": 1.538
  },
  {
   "label": "noisy-or, tiers",
   "series": "CD-NOD",
   "value": 1.462
  },
  {
   "label": "noisy-or, tiers",
   "series": "PC on the pooled rows",
   "value": 1.45
  }
 ]
}
</script>
</div>

- **Sparse mechanism shift orients the most edges.** Without tiers its arrowhead F1 is
  0.057 above PC's on the pooled rows (Holm p < 0.0001) and 0.040 above CD-NOD's
  (p = 0.035), and it gives a valid adjustment set for 10 points more of the
  cause–effect pairs than PC, though 3.5 points more invalid ones too.
- **It refuses 10 of the 80 datasets without tiers**, where the graph PC finds in the
  pooled rows stands for no directed acyclic graph.
- **CD-NOD is level with PC on the pooled rows**: with one or two changed mechanisms
  among 6–10, no paired difference is significant after Holm; its gain is the
  regime's own edges, which it finds.

## Data with exact relations

Sometimes a variable is an exact function of others, with no noise of its own, like a
total that is always the sum of its parts. That breaks an assumption most learners rely
on (faithfulness). DGES ([#1261](https://github.com/cram2/cognitive_robot_abstract_machine/pull/1261))
is built for this case; the benchmark adds none, one or two such nodes to random graphs:

<div class="chart" data-chart="dots">
<script type="application/json">
{
 "series": [
  "DGES",
  "GES (BIC)",
  "PC (Fisher z)"
 ],
 "x_title": "edges found (adjacency F1, higher is better)",
 "label_title": "Data",
 "digits": 2,
 "tooltip_format": ".2f",
 "zero": false,
 "offset": true,
 "step": 30,
 "note": "Without tiers; 6–15 nodes and 1,000–4,000 rows, 60 datasets per point (#1261). PC (Fisher z) only where it finished.",
 "rows": [
  {
   "label": "linear Gaussian, no exact node",
   "series": "DGES",
   "value": 0.884
  },
  {
   "label": "linear Gaussian, no exact node",
   "series": "GES (BIC)",
   "value": 0.888
  },
  {
   "label": "linear Gaussian, no exact node",
   "series": "PC (Fisher z)",
   "value": 0.828
  },
  {
   "label": "linear Gaussian, 1 exact node",
   "series": "DGES",
   "value": 0.819
  },
  {
   "label": "linear Gaussian, 1 exact node",
   "series": "GES (BIC)",
   "value": 0.835
  },
  {
   "label": "linear Gaussian, 1 exact node",
   "series": "PC (Fisher z)",
   "value": 0.781
  },
  {
   "label": "linear Gaussian, 2 exact nodes",
   "series": "DGES",
   "value": 0.736
  },
  {
   "label": "linear Gaussian, 2 exact nodes",
   "series": "GES (BIC)",
   "value": 0.738
  },
  {
   "label": "linear Gaussian, 2 exact nodes",
   "series": "PC (Fisher z)",
   "value": 0.737
  },
  {
   "label": "linear non-Gaussian, no exact node",
   "series": "DGES",
   "value": 0.905
  },
  {
   "label": "linear non-Gaussian, no exact node",
   "series": "GES (BIC)",
   "value": 0.918
  },
  {
   "label": "linear non-Gaussian, no exact node",
   "series": "PC (Fisher z)",
   "value": 0.841
  },
  {
   "label": "linear non-Gaussian, 1 exact node",
   "series": "DGES",
   "value": 0.81
  },
  {
   "label": "linear non-Gaussian, 1 exact node",
   "series": "GES (BIC)",
   "value": 0.814
  },
  {
   "label": "linear non-Gaussian, 1 exact node",
   "series": "PC (Fisher z)",
   "value": 0.719
  },
  {
   "label": "linear non-Gaussian, 2 exact nodes",
   "series": "DGES",
   "value": 0.735
  },
  {
   "label": "linear non-Gaussian, 2 exact nodes",
   "series": "GES (BIC)",
   "value": 0.746
  },
  {
   "label": "linear non-Gaussian, 2 exact nodes",
   "series": "PC (Fisher z)",
   "value": 0.735
  },
  {
   "label": "nonlinear additive, no exact node",
   "series": "DGES",
   "value": 0.706
  },
  {
   "label": "nonlinear additive, no exact node",
   "series": "GES (BIC)",
   "value": 0.705
  },
  {
   "label": "nonlinear additive, no exact node",
   "series": "PC (Fisher z)",
   "value": 0.707
  },
  {
   "label": "nonlinear additive, 1 exact node",
   "series": "DGES",
   "value": 0.698
  },
  {
   "label": "nonlinear additive, 1 exact node",
   "series": "GES (BIC)",
   "value": 0.698
  },
  {
   "label": "nonlinear additive, 1 exact node",
   "series": "PC (Fisher z)",
   "value": 0.685
  },
  {
   "label": "nonlinear additive, 2 exact nodes",
   "series": "DGES",
   "value": 0.677
  },
  {
   "label": "nonlinear additive, 2 exact nodes",
   "series": "GES (BIC)",
   "value": 0.68
  },
  {
   "label": "nonlinear additive, 2 exact nodes",
   "series": "PC (Fisher z)",
   "value": 0.687
  }
 ]
}
</script>
</div>

- **DGES does no better than plain GES.** On the same datasets no difference in SHD,
  adjacency F1, arrowhead F1 or the identified shares is significant (Holm p ≥ 0.25).
- **Exact nodes cost both searches false edges:** on linear Gaussian data their adjacency
  precision falls from 0.85 to 0.70 with two exact nodes.
- **PC with Fisher's z breaks on linear data with exact nodes:** the correlation matrix is
  singular. Without tiers it fails 18 and 39 of 60 linear Gaussian runs with one and two
  exact nodes. On nonlinear data it finishes every run.
