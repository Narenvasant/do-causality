---
hide:
  - navigation
---

# Robots

<p class="lead">When a robot's plan fails, the error names the step that failed. Often
another step caused it: a grasp that was too fast, a joint wound up to its limit, fingers
that slipped on a wet cup. Causal diagnosis finds the cause, says which variables decide
the outcome, and, where the data allow it, corrects the cause and tries again.</p>

<div class="grid cards" markdown>

-   :material-cube-outline: __[Stacking a tower](#stacking-a-tower-identify-the-cause-then-correct-it)__

    ---

    Panda: identify which parameter made a cube slip, correct it, stack on the retry.

-   :material-cup-water: __[Pouring water and beer](#pouring-water-and-beer)__

    ---

    HSR: a cup that slips while pouring, and a full Weißbier that stops before it spills.

-   :material-package-variant: __[Picking from clutter](#picking-from-clutter-explained-live)__

    ---

    Tracy: causal answers from 300 recorded picks, live while it works.

-   :material-hand-back-right-outline: __[Grasps that do not hold](#why-did-the-grasp-not-hold)__

    ---

    HSR: every declared cause of a lost grasp, with its value.

</div>

## Stacking a tower: identify the cause, then correct it

A Franka Panda stacks cubes into towers in MuJoCo. The physics is turned into events
(grasp, loss of grasp, contact, support) by Segmind, so the robot knows when a cube slid
out of its fingers. Then the causal part takes over.

<div class="diagram">
--8<-- "assets/diagrams/panda-graph.svg"
</div>

- **The causal model.** For each action, a tree is fitted on the *successful* attempts, and
  it is a causal circuit: the action's ten parameters are the causes, the final height of
  the stacked cube the effect.
- **Identification.** A failed attempt is judged against the height of the cube it
  stacked. A parameter is *anomalous* when the successful attempts support its value at
  most 25% as well as its best value; one per action is named the *primary cause*.
- **Correction.** The primary cause is set to the value the successful attempts support
  best, and the stack is tried again.

<div class="chart" data-chart="diagnosis" data-source="panda"></div>

In tower 1 each of the three cubes slid out of the fingers once. Every time, the
successful attempts gave the failed value of one pick-up parameter no support at all,
and the corrected value clear support:

| cube | primary cause (pick up) | failed value | corrected value | retry |
|---|---|---|---|---|
| cube1 onto cube0 | grasp closing velocity | 0.275 | 0.119 | **stacked** |
| cube2 onto cube1 | pre-approach velocity | 0.262 | 0.147 | **stacked** |
| cube3 onto cube2 | grasp velocity | 0.270 | 0.089 | **stacked** |

For the place action the primary cause was the placing velocity each time.

<div class="video-grid" markdown>

<figure markdown>
<div class="video"><video controls preload="metadata" playsinline poster="../assets/videos/panda_updated_iteration.jpg"><source src="../assets/videos/panda_updated_iteration.mp4" type="video/mp4"></video></div>
<figcaption><strong>The current iteration.</strong> Each cube that slips is diagnosed (right: the events Segmind reads from the physics, and the causal diagnosis with each parameter's failed and corrected value), retried with the corrected parameters, and stacked: "recovered after 1 retry".</figcaption>
</figure>

<figure markdown>
<div class="video"><video controls preload="metadata" playsinline poster="../assets/videos/panda_first_iteration.jpg"><source src="../assets/videos/panda_first_iteration.mp4" type="video/mp4"></video></div>
<figcaption><strong>Where it started.</strong> The first iteration already named causes (grasp velocity, closing velocity, object friction), but its retries still failed: 4 diagnoses in 3 towers, none recovered. The fixes since then are what make the current iteration stack.</figcaption>
</figure>

</div>

## Pouring water and beer

The HSR picks up a cup or a bottle and pours. The robot, the grasp and the pour are a CRAM
plan running in MuJoCo physics; the liquid is an Isaac Sim PhysX fluid replayed on the
recorded motion of the vessel. The pouring action declares what decides whether the
vessel stays in the hand, so a failure comes with its causes.

<div class="diagram">
--8<-- "assets/diagrams/pour-graph.svg"
</div>

<div class="video-grid" markdown>

<figure markdown>
<div class="video"><video controls preload="metadata" playsinline poster="../assets/videos/pour_water.jpg"><source src="../assets/videos/pour_water.mp4" type="video/mp4"></video></div>
<figcaption><strong>Water, the nominal pour.</strong> The HSR carries a cup of water to the bowl and pours; every particle stays in the cup until it lands in the bowl.</figcaption>
</figure>

<figure markdown>
<div class="video"><video controls preload="metadata" playsinline poster="../assets/videos/pour_wet_cup_slips.jpg"><source src="../assets/videos/pour_wet_cup_slips.mp4" type="video/mp4"></video></div>
<figcaption><strong>Wet fingers.</strong> At a sliding friction of 0.025 the cup slips out during the pour. The diagnosis names the closing step of the grasp and lists every declared cause with this run's value, tilt angle and squeeze included, and it shows what is still missing: the cup has no measured density yet, so its mass reads 0.</figcaption>
</figure>

<figure markdown>
<div class="video"><video controls preload="metadata" playsinline poster="../assets/videos/pour_beer_stop_at_rim.jpg"><source src="../assets/videos/pour_beer_stop_at_rim.mp4" type="video/mp4"></video></div>
<figcaption><strong>A full Weißbier, stopped at the rim.</strong> Beer and foam are two particle systems; new foam forms in proportion to the impact energy of each drop. The robot stops pouring when the coming head would reach the rim, with beer left in the bottle.</figcaption>
</figure>

<figure markdown>
<div class="video"><video controls preload="metadata" playsinline poster="../assets/videos/pour_beer_physics_foam.jpg"><source src="../assets/videos/pour_beer_physics_foam.mp4" type="video/mp4"></video></div>
<figcaption><strong>Poured straight in.</strong> Without the stop, the head made by the falling beer rises and overflows: the foam comes from the simulated impacts, not from a script.</figcaption>
</figure>

</div>

<figure markdown>
<div class="video"><video controls preload="metadata" playsinline poster="../assets/videos/pour_beer_ein_prosit.jpg"><source src="../assets/videos/pour_beer_ein_prosit.mp4" type="video/mp4"></video></div>
<figcaption><strong>Ein Prosit.</strong> The same pour with sound: a synthesized brass band and choir singing the public-domain "Ein Prosit", with a freely licensed text-to-speech voice.</figcaption>
</figure>

## Picking from clutter, explained live

<figure markdown>
<div class="video"><video controls preload="metadata" playsinline poster="../assets/videos/tracy_causal_diagnosis.jpg"><source src="../assets/videos/tracy_causal_diagnosis.mp4" type="video/mp4"></video></div>
<figcaption>Tracy, a dual-arm robot, picks milk cartons from clutter in MuJoCo, inside the cramera interface. The causal answers come from 300 recorded picks: how grip, crowding and the cartons pushed aside change the chance of a lift, adjusted for the environment. When a pick fails, the diagnosis reasons step by step about what would have changed the outcome and what to change next time.</figcaption>
</figure>

- Each card answers one causal question in plain words, backed by the recorded picks
  that had the same environment, with a bar for the effect of setting that cause
  yourself.
- The diagnosis of a failed run says what happened, what could explain it, how each
  candidate cause would have changed the outcome, and which one to change. The
  experiment is open as
  [#715](https://github.com/cram2/cognitive_robot_abstract_machine/pull/715).

## Which step caused the failure?

[#1047](https://github.com/cram2/cognitive_robot_abstract_machine/pull/1047) builds a
causal graph over the runs of a plan's nodes from the plan itself (nothing is learned):
the plan tree, start and end conditions, and what each node changes in the world and
reads from it.

<div class="diagram">
--8<-- "assets/diagrams/failure-diagnosis.svg"
</div>

- A failure is traced from the node it was reported for down to where it started, then
  back to the earlier nodes that changed what that node read.
- A stall blamed on an earlier node is **checked by experiment**: the stalled task is
  retried in a copy of the world, free to move its whole chain. If it then reaches its
  goal, the earlier node is confirmed; if not, no other node is blamed.
- It tells apart a stalled task, a collision, a node failed by another node's condition,
  a node that failed on its own observation, and a step that ran out of candidates;
  12 scenarios on the PR2 and the HSR, including a negative control.
- A stall at a joint limit is blamed on the node that **wound the joint up**, confirmed by
  retrying with the joint unwound or put back
  ([#1085](https://github.com/cram2/cognitive_robot_abstract_machine/pull/1085)).

## Why did the grasp not hold?

[#1114](https://github.com/cram2/cognitive_robot_abstract_machine/pull/1114) watches every
grasp from the finger joints alone, so it works in any simulator and on the real robot.
When the fingers close on nothing, or the object slips out, the diagnosis names the step
that set up the grasp and **every cause the actions declare, with its value**: the
object's mass (from its material's measured density,
[#1088](https://github.com/cram2/cognitive_robot_abstract_machine/pull/1088)), its
friction and elasticity, the grasp pose, and the gripper's settings.

<div class="video-grid" markdown>

<figure markdown>
<div class="video"><video controls preload="metadata" playsinline poster="../assets/videos/hsr_grasp_not_held.jpg"><source src="../assets/videos/hsr_grasp_not_held.mp4" type="video/mp4"></video></div>
<figcaption>Once the carton slips out while the robot drives away; once the fingers close above it on nothing. Each time the diagnosis names where the grasp was set up and lists every declared cause with this run's value.</figcaption>
</figure>

<figure markdown>
<div class="video"><video controls preload="metadata" playsinline poster="../assets/videos/hsr_milk_carton_not_held.jpg"><source src="../assets/videos/hsr_milk_carton_not_held.mp4" type="video/mp4"></video></div>
<figcaption>Milk is grasped at the carton it is sold in, so the diagnosis reads the paperboard's measured elasticity and wall thickness instead of "unknown" (<a href="https://github.com/cram2/cognitive_robot_abstract_machine/pull/1177">#1177</a>).</figcaption>
</figure>

</div>

Four objects, each grasped at four frictions and once 12 cm too high (one run each, as the
physics is deterministic):

<div class="chart" data-chart="statusgrid">
<script type="application/json">
{
  "columns": ["friction 0.3", "friction 0.1", "friction 0.04", "friction 0.02", "grasp 12 cm too high"],
  "rows": [
    {"row": "milk, 1.01 kg", "cells": ["held", "held", "slipped out", "slipped out", "never held"]},
    {"row": "bread, 0.23 kg", "cells": ["held", "held", "held", "held", "never held"]},
    {"row": "apple, 0.25 kg", "cells": ["held", "held", "held", "held", "never held"]},
    {"row": "orange, 0.27 kg", "cells": ["held", "held", "held", "held", "never held"]}
  ],
  "note": "HSR in MuJoCo, pick up → carry → place, finger contact only (#1114)."
}
</script>
</div>

Every one of the 6 failures was caught and diagnosed, with the right causes listed; none
of the 14 held grasps raised an alarm.
