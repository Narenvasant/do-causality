---
hide:
  - navigation
---

# Robots

<p class="lead">When a robot's plan fails, the error names the step that failed. Often
another step caused it: a base parked too far away, a joint wound up to its limit, a
grasp that never held. Causal diagnosis traces the failure back to its cause, and says
which variables decide the outcome.</p>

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

<figure markdown>
<div class="video"><video controls preload="metadata" playsinline poster="../assets/videos/hsr_grasp_not_held.jpg"><source src="../assets/videos/hsr_grasp_not_held.mp4" type="video/mp4"></video></div>
<figcaption>The HSR in MuJoCo. Once the carton slips out while the robot drives away; once the fingers close above it on nothing. Each time the diagnosis names where the grasp was set up and lists every declared cause with this run's value.</figcaption>
</figure>

| object | mass | friction 0.3 | friction 0.1 | friction 0.04 | friction 0.02 | grasp 12 cm too high |
|---|---|---|---|---|---|---|
| milk | 1.01 kg | held | held | **slipped out** | **slipped out** | **never held** |
| bread | 0.23 kg | held | held | held | held | **never held** |
| apple | 0.25 kg | held | held | held | held | **never held** |
| orange | 0.27 kg | held | held | held | held | **never held** |

Every one of the 6 failures was caught and diagnosed, with the right causes listed; none
of the 14 held grasps raised an alarm.

<figure markdown>
<div class="video"><video controls preload="metadata" playsinline poster="../assets/videos/hsr_milk_carton_not_held.jpg"><source src="../assets/videos/hsr_milk_carton_not_held.mp4" type="video/mp4"></video></div>
<figcaption>Milk is grasped at the carton it is sold in, so the diagnosis reads the paperboard's measured elasticity and wall thickness instead of "unknown" (<a href="https://github.com/cram2/cognitive_robot_abstract_machine/pull/1177">#1177</a>).</figcaption>
</figure>
