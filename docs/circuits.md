---
hide:
  - navigation
---

# Causal circuits

<p class="lead">A causal circuit turns a learned probability distribution into one that
answers <em>what happens if I do X</em> exactly, and refuses when it cannot.</p>

## What a circuit is

!!! info "More on circuits"
    Circuits, their properties, their two representations and how they are learned are
    shown on [Probabilistic models in CRAM](https://narenvasant.github.io/probabilistic-models/circuits/),
    the visual tour of the package these causal circuits belong to.

A probabilistic circuit is a learned distribution written as a graph of **sums**
(mixtures) and **products** (independent parts) over simple distributions at the
leaves. Any marginal or conditional probability is one bottom-up pass through it, so
its cost grows linearly with the circuit's size.

<div class="diagram">
--8<-- "assets/diagrams/circuit.svg"
</div>

`CausalCircuit` ([#254](https://github.com/cram2/cognitive_robot_abstract_machine/pull/254))
wraps a fitted circuit and adds the causal operations:

- **`backdoor_adjustment`** returns \(P(\text{effect} \mid do(\text{cause}))\) as a new circuit, so
  every question about the effect is again one pass;
- **causal strength and ranking**: which of several candidate causes moves the effect
  most, and to which region it should be set;
- a **support-determinism check** that runs before any of it: if a branch mixes values
  of the cause, adjustment would return a number that is not an interventional
  probability, so the circuit refuses instead
  ([#638](https://github.com/cram2/cognitive_robot_abstract_machine/pull/638) made that
  check strict; [#710](https://github.com/cram2/cognitive_robot_abstract_machine/pull/710)
  stopped one range from being counted twice).

## Asking it a question

Causal queries are written in CRAM's entity query language (EQL). `cause` marks the
variable to intervene on, `causes_effect` names the outcome, and `confounder` marks what
to adjust for ([#560](https://github.com/cram2/cognitive_robot_abstract_machine/pull/560)).
The guide's own example: ice cream sales and drownings both rise in summer.

```python
from krrood.entity_query_language.factories import a, cause, confounder

# Seeing: the search cannot separate summer from ice cream.
naive = a(SummerStatistics)(ice_cream_sales=cause)
naive.causes_effect(naive.drowning_incidents == DrowningLevel.HIGH)
backend.rank_causes(naive)[0].effect_probability_given_region
# 0.7: the same number plain conditioning gives

# Doing: season is summed back out.
adjusted = a(SummerStatistics)(season=confounder, ice_cream_sales=cause)
adjusted.causes_effect(adjusted.drowning_incidents == DrowningLevel.HIGH)
backend.rank_causes(adjusted)[0].effect_probability_given_region
# 0.5: ice cream has no effect on drownings once season is accounted for
```

The same query works on any backend; only the probabilistic backend reads `cause` and
`causes_effect`, the others filter exactly like an ordinary `.where()`. Since
[#878](https://github.com/cram2/cognitive_robot_abstract_machine/pull/878) the
`confounder` marks are optional: with a [learned graph](graphs.md) the backend picks the
adjustment set itself, and checks the ones it is given.

## Objects and their parts

A robot's world is relational: a scene holds objects, a molecule holds atoms, a pick
happens in a cluttered bin. **Relational circuits** model a class together with its
collections of exchangeable parts, joined through aggregation statistics such as *how
many objects are in the scene*.

- [#595](https://github.com/cram2/cognitive_robot_abstract_machine/pull/595) keeps the
  values a relational circuit used to discard while grounding a query, so they can be
  causes: the object count of a scene becomes something you can intervene on.
- [#635](https://github.com/cram2/cognitive_robot_abstract_machine/pull/635) fits every
  value of a cause under its own branch, on the class and on its parts alike
  (`StratifiedLearning`), which is exactly what support determinism needs.
- [#604](https://github.com/cram2/cognitive_robot_abstract_machine/pull/604) and
  [#711](https://github.com/cram2/cognitive_robot_abstract_machine/pull/711) ran it on
  real data: the 188 molecules of the CTU Mutagenesis dataset. See the
  [case studies](case-studies.md#molecules).

## Any circuit type, faster

CRAM has two circuit representations: graphs of sum and product units, and **layered
circuits** that store each layer as tensors.
[#758](https://github.com/cram2/cognitive_robot_abstract_machine/pull/758) made
`CausalCircuit` generic in the representation it wraps. Causal queries run in either,
give **identical answers** ([#763](https://github.com/cram2/cognitive_robot_abstract_machine/pull/763)
checks every causal test both ways), and run **4–11× faster in the layered form**, more as
the data grow. [#767](https://github.com/cram2/cognitive_robot_abstract_machine/pull/767)
and [#775](https://github.com/cram2/cognitive_robot_abstract_machine/pull/775) carry
that through relational groundings and EQL end to end.

<figure markdown>
<div class="video"><video controls preload="metadata" playsinline poster="../assets/videos/circuit_do.jpg"><source src="../assets/videos/circuit_do.mp4" type="video/mp4"></video></div>
<figcaption>How do() runs inside a circuit: keep the branches of the chosen cause region, reweight the confounder by P(z), read off the effect.</figcaption>
</figure>
