# INTACT-Zero Does Not Establish That JEPA Is Solved

[中文全文](README.zh-CN.md) · [PDF](technical-comment.pdf) · [Paired results](audit/summary.csv) · [Reproduction instructions](audit/README.md) · [Postscript](#postscript)

**Lee7417** · Independent technical comment · 27 December 2026

*A request for evidence or correction, even if every demonstration replicates.*

## Abstract

Junhan Sun announced on 13 December 2026 that he had completely solved JEPA. Ten days later he shared INTACT-Zero robot demonstrations. Suppose every reported success replicates. Which part of the earlier claim would that establish? We separate task success, control by a particular model and the contribution of prediction. A replay counterexample shows why even continuous video cannot identify the controller. An earlier ablation changes both training and execution, leaving the source of a 53.45-point gap unresolved. In 1,800 paired comparisons from the earlier CLEAR-LeWM benchmark, the Strict protocol yields a gap of just three successes despite 179 disagreements. An invertible translation also reverses a published collapse classification. These findings expose limits on inference from the available evidence. Even full replication would establish transfer on the tested tasks. It would leave both the claim of a complete solution and the verdict on language models unproved.

## 1. What exactly was solved?

**“I’ve completely solved JEPA” [1] makes a claim about work already done.** The promise to release code and the prediction of a multimodal era can wait for future events. The claim of completion has a date. What problem had been solved by 13 December? What result would have counted as a failure? Which test had already ruled it out?

Joint-embedding predictive architectures (JEPAs) span masked image prediction [4] and forecasting the consequences of robot actions [5]. The name supplies no common pass criterion. The 23 December announcement describes transfer from simulation to hardware [3]. **Was that demonstration meant to substantiate the earlier claim?** If so, explain how transfer meets the criterion for a complete solution. If not, identify the result readers should examine instead.

Grant independent verification of the videos, the roughly 18 million parameters, simulation-only training and success on every task. One controller might use an online forecast to act. Another could learn from prediction during training and discard the predictor at deployment [22]. Both could pass. What in the success record distinguishes them? The tests below address alternative meanings of “solved.” The relevant test depends on the claim you defend.

A reader in issue 6 challenged the wording and praised the work [30]. **On the public record, “completely” remains an overclaim.** Evidence disclosed later could document an earlier result. A result first achieved later cannot make the earlier claim true when it was made. If the evidence supports only transfer on these tasks, correct the claim accordingly.

**An impressive result can coexist with an unjustified claim. The former does not excuse the latter.**

## 2. The missing link between a checkpoint and a motor

### 2.1. Evidence and method

We checked the public statements through 26 December 2026 UTC [1–3, 6], the project site [7], the complete file listing at revision `d592ca1` [8], two clips [9, 10], the earlier papers [11, 12] and the records identified below. We inspected the marker preview once per second and at three frames per second from 9 to 13 s. Section 5 is a recount of released outcomes. The other experiments proposed here remain unrun.

The repository lists 49 files, including 17 videos. The marker task’s “Sim Data” button opens an eight-second MP4 [17]. We found neither a runnable Zero policy nor its weights, training pipeline or synchronized command logs in that snapshot. On the site, the letters J, E, P and A specify a block arrangement. They tell us nothing about the prediction target, loss or deployment path.

### 2.2. Why a perfect video still falls short

**Proposition.** An external video of a trajectory cannot, in general, identify which source supplied the commands accepted by the robot.

**Proof by counterexample.** Consider two runs with the same initial state, disturbances and camera conditions. In the first, a policy controls the arm. In the second, a device replays the exact sequence of commands from the first run at the same times. The policy still runs, but the controller ignores its outputs. At each step the physical system receives the same input from the same state, so it reaches the same next state. By induction the visible trajectories coincide. A deterministic policy receiving the same observations could even produce identical inference logs in both runs. Only the first run gives it control.

Teleoperation and alternative controllers can produce similar task outcomes [15]. **We found no evidence that anyone substituted a model, replayed commands or teleoperated these trials.** The point is that video continuity and control provenance answer different questions. Sun clarified that “one shot” refers to a continuous take [6].

### 2.3. An attribution test the earlier project already suggests

The earlier INTACT project specifies a checkpoint digest, parameter sharing, data split, controller, seeds and episode counts [18]. Start there. Even a perfect match between policy outputs and motor commands would pass the replay counterexample. **Which input did the final controller actually select, and which record shows that choice?**

For the marker run, align observations, model outputs, source selection and accepted commands on one clock. Include the checkpoint identifier, filters, overrides and resets. Account for perception and task selection in the parameter count. Release the weights, inference code and training recipe. If the original trace was never recorded, say so. A new instrumented run could establish present capability. It cannot recover the provenance of an earlier recording.

## 3. The empty trip to the cup

In the [34.7-second marker preview](https://roboparty.github.io/INTACT-Zero/media/previews/pen_preview.mp4#t=9,21) [9], the left arm has already placed the blue marker. The right arm attempts to pick up the red one. At 10.5 s the gripper is moving away while the red marker lies on the table. At 11.8 s the empty gripper is at the cup. It opens, withdraws, approaches the marker again at about 15.7 s and carries it to the cup. By 20 s both markers are inside.

![Nine frames of the marker task. The gripper reaches the cup empty at 11.80 s and carries the red marker at 18.30 s.](figures/marker-frames.jpg)

*Figure 1. [Grasp, empty trip and retry, 9–20 s](https://roboparty.github.io/INTACT-Zero/media/previews/pen_preview.mp4#t=9,21). Nine timestamped frames from RoboParty’s marker preview, arranged in reading order. The separate 11:50 evaluation uses a different clock. [Source and notices](figures/README.md).*

### 3.1. Could the controller have changed course?

A queued placement, an occluded view and a fresh decision made despite a visible miss can all explain the footage. The camera we watched need not be the camera the policy saw. The reported 5 ms per inference on an RTX 5060 [7] gives no deadline for cancelling a command.

**Did Zero decide to go to the cup after it could see the miss, or did the robot merely execute an older decision?** For seconds 9–20, mark the first sensor evidence of failure, the inference that consumed it and the last instant at which the move could be cancelled. Trace the executed move to the observation that generated it. A command dispatched after the miss may still have been computed before it.

A controller could finish a queued placement, then start a new pick whenever a marker remains on the table. That rule predicts the empty trip and the successful return without representing the earlier grasp as a failure. QT-Opt demonstrated regrasping in 2018 [19, Fig. 4]. **What did Zero do after a miss that it would not also have done on seeing a fresh marker in the same pose?** Compare those histories from matched observable states. A difference would warrant investigating memory. A retry alone cannot identify the mechanism.

## 4. What explains the 53.45-point gap?

INTACT v2, Appendix E [11], reports PushT waypoint success of 81.89%, 79.78% and 72.56% at forward-loss weights 1.0, 0.3 and 0.1. That trend favors predictive supervision. At 28.44%, the authors both remove the loss and bypass the predictor, concluding that “action learning does not replace world prediction.” **Where is the zero-weight comparison that holds execution fixed?**

Let `S[t,r]` denote success in percent. Set `t = 1` for the unit prediction weight and `t = 0` for its removal. Set `r = 1` for the original execution rule and `r = 0` for the bypass rule. Using the displayed percentages, we can decompose the contrast exactly.

```
(1)  53.45 = S[1,1] − S[0,0]
           = (S[1,1] − S[1,0])
           + (S[1,0] − S[0,0])
```

The first difference changes execution at fixed weights. The second changes training under bypass. If the unreported `S[1,0]` were 80%, the latter would be 51.56 points. At 30%, it would be 1.56 points. Both hypothetical values fit the published endpoints. To estimate the training effect under normal execution would instead require `S[0,1]`, if that execution is well defined without the loss. **Which of these effects does the headline difference measure on its own? Neither.**

### 4.1. What the bypass actually does in one public runtime

In the earlier repository, one branch appends a requested waypoint or terminal goal to the latent history instead of predicting the action’s consequence [21]. For a later block, this can mean conditioning on where the system was asked to go as though it got there. **Did the 28.44% run use that branch?** Publish the flags, revision, number of blocks actually executed and the fully trained checkpoint’s score under precisely that bypass. If bypass affects only discarded predictions and never alters later inputs, timing or actions, its execution effect vanishes. We have not established that this branch produced that row or ran on Zero.

### 4.2. Does the forecast ever reach the actuator?

In the standard Direct path [11, Fig. 2], the actor chooses the first block before forward rollout. Executing just that block before observing again yields 89.11% on matched PushT. Executing five yields 87.44%. Observation frequency also changes. The difference cannot show that forecasting hurts. But the first result establishes that strong control here can occur without acting on later predicted states.

On ClickBell the earlier system takes a new observation after one block, with 24 successes in 40 physical trials after 16,000 simulated episodes [11]. La-JEPA independently reports a 4.8-point cost from removing future prediction during training on clean RoboTwin scenes, despite never predicting futures at inference [22]. **Which executed action in Zero first depends on a forecast?**

Restore the simulator, controller, sensor history, randomness and queue. Substitute a forecast from a matched trial at fixed latency. Find the first accepted command that changes. This tests dependence. Compare outcomes under genuine and matched substitute forecasts to test usefulness. A controller can depend on a prediction that makes it worse.

## 5. Three successes apart, 179 disagreements

### 5.1. A paired reanalysis of public records

We chose PushT because it is the task behind the ablation in Section 4. We used every joint SADL+INTACT Direct and Guarded A PushT result in CLEAR-LeWM v1.0.0 [23, 24]. Direct uses the actor. Guarded A adds a search initialized by the actor, sampling 128 candidates per iteration for three iterations. The two modes have different compute budgets.

Within each protocol we matched runtime checkpoint and manifest digests, training seed, evaluation seed, pair index, source episode and start step. The 36 files cover three training seeds (3072–3074), three evaluation seeds (0, 1, 42), 100 starts per manifest, two controllers and two protocols. We counted outcomes from the records without rerunning the policies.

**Table 1. Paired PushT outcomes. Each row contains 900 pairs.**

| Protocol | Both succeed | Direct only | Guarded only | Both fail | Disagree |
| --- | --- | --- | --- | --- | --- |
| Moderate | 735 | 39 | 54 | 72 | 93 (10.33%) |
| Strict | 574 | 91 | 88 | 147 | 179 (19.89%) |

On Strict, Direct succeeds 665 times and Guarded A 662 times. The net difference is three. Counting the 88 wins unique to Guarded A while ignoring the 91 unique to Direct would reverse the impression. The net changes by training seed are −7, +2 and +2. On Moderate, Guarded A gains 54 and loses 39, a net gain of 15.

For a two-case check, compare the [Direct record](https://github.com/DavidSunok/CLEAR-LeWM/blob/18275b66b26899ea451ecdfacf4710a7c3062e5c/results/v1.0.0/runs/intact-four_task-3072-direct-pusht-strict-0.json) with the [Guarded A record](https://github.com/DavidSunok/CLEAR-LeWM/blob/18275b66b26899ea451ecdfacf4710a7c3062e5c/results/v1.0.0/runs/intact-four_task-3072-guarded_a-pusht-strict-0.json) for Strict, training seed 3072 and evaluation seed 0. At pair index 28 (episode 6124, step 55) only Direct succeeds. At index 40 (episode 7890, step 13) only Guarded A succeeds. The same two files can support opposite anecdotes.

**Even the same start can tell opposite stories.** Across the three training seeds, 118 of 300 Strict starts have at least one disagreement. On 15, each controller wins alone under a different seed. At evaluation seed 0, pair 98 (episode 18284, step 16), only Guarded A succeeds with training seeds 3072 and 3073. Only Direct succeeds with 3074. The start is fixed. The checkpoint changes. The winner reverses.

[Paired trials](audit/pairs.csv) · [Cross-seed results](audit/cross_seed.csv) · [36 sources](audit/sources.csv) · [Recount script](audit/recount.py)

### 5.2. What this means for the marker demonstration

A reel of all 88 Strict wins unique to Guarded A would contain 88 genuine successes for the controller that won less often overall. Every clip could be authentic. The ranking would still be wrong. This is a demonstration of selection effects in the benchmark, with no assumption about how the Zero clips were chosen.

These are paired simulation outcomes from an earlier system. The two modes run separately. A disagreement is neither an actual retry nor an isolated effect of prediction. Scenes recur across training seeds, and the protocols use different manifests. We make no independence or significance claim.

For Zero, report all four cells against a matched baseline. Count every eligible reset and every failed attempt. **How many successes did prediction add, and how many baseline successes did it cost?** Publishing only the first number could reverse the conclusion.

## 6. What an 18M robot comparison actually finds

### 6.1. A related deployment with published denominators

On 14 December the InSpatio team published a PiPER pick-and-place study [25]. It credits RoboParty for INTACT training and integration support. Its roughly 18M INTACT trained from scratch and a pretrained 3.3B vision-language-action model, π0.5, used the same 4,400 simulated task demonstrations across 22 objects. No checkpoint link establishes that this INTACT is Zero.

**Table 2. Real-robot success. Counts reconstructed by the project from Table 3 and Appendix D [25, 26].**

| Policy | In distribution | Changed lighting | Held-out objects |
| --- | --- | --- | --- |
| INTACT | 71/88 (80.7%) | 19/44 (43.2%) | 20/40 (50.0%) |
| π0.5 | 81/88 (92.0%) | 39/44 (88.6%) | 32/40 (80.0%) |

The changed-lighting protocol separates the systems by 20 successes in 44 trials each. Relative to the in-distribution figures, INTACT drops 37.5 points and π0.5 drops 3.4. Scale, pretraining and architecture differ, and placements vary across protocols. Isolate lighting by fixing object pose and camera geometry. **Which lighting conditions, objects and camera views did the Zero team first encounter after freezing the checkpoint and deployment settings?**

### 6.2. A trajectory count conceals the data-generation problem

In the same study, changing physics and appearance randomization for π0.5 raised lighting-shift success from 40.9% to 88.6%. With full randomization, improving the expert raised held-out-object success from 47.5% to 80.0% [25, Table 5]. These are π0.5 ablations. They show why fixing the number of demonstrations leaves considerable room for changes elsewhere.

Zero reports 500–1,000 simulated trajectories per task and zero real-world fine-tuning [7]. How many generation attempts, rejected episodes, rerenders and hardware evaluations produced the final selection? Which physical observations informed calibration, task design, gripper settings or checkpoint choice? A frozen network can still be selected against the test scene.

### 6.3. The same name covers different control paths

InSpatio’s INTACT uses a predicted state before decoding 32 joint targets. It executes 16 at 20 Hz, a nominal 800 ms between predictions despite about 9.5 ms per query [25]. The earlier Direct path in Section 4 chooses a block before its forward rollout. Which graph does Zero implement? The model name cannot settle the order of operations.

For a clean transfer test, lock the simulator, teacher, checkpoint and deployment settings before a third party selects unseen layouts. Report results by object and lighting condition, including resets, with an identical evaluation for a matched imitation baseline. A claim of zero weight updates is narrower than a claim of zero adaptation to the test setup.

## 7. A collapse label can flip without losing information

### 7.1. A counterexample to the stronger interpretation

If “solved” means preventing collapse, SADL reports 5 of 10 runs classified as collapsed without SADL and 0 of 10 with it on four-task LeWM with Flash attention and SIGReg [12, Table 1]. Even a 20% risk would give zero failures in ten independent runs with probability 0.8^10 ≈ 10.7%. This illustration assumes a common risk. What exactly did the authors count? The epoch-two rule flags a sample-variation energy fraction below 0.05.

Take a centered matrix of features `X` whose rows have mean squared norm `v > 0` (the trace of the population covariance). Assume the energy floor is inactive. Add the same vector `c` to every row of `X` and call the result `X′`. The centered covariance is unchanged. The total mean squared norm increases by the squared length of the translation. From SADL Eq. 2 and its definition of the fraction [12], we obtain

```
(2)  f(X)  = 1
     f(X′) = v / (v + ‖c‖²)
```

Choose the squared length of `c` to equal 24 times `v`. The fraction falls from 1 to 0.04. **The translated batch now meets the collapse threshold. Every pairwise difference is exactly the same.** Subtracting the constant recovers every original feature. Even the output of an affine probe can be preserved by adjusting its bias.

This is a limit on the interpretation of the score. SADL itself varies a shared bias while holding the informative weights fixed [12, Table 32C]. An offset can matter for optimization. Table 1 also reports a real gain in mean control success from 31.9% to 65.0%.

**Can the score be perfect when the gripper state is unknowable?** Take four equally likely scenes, crossing two backgrounds with an empty or loaded gripper. Encode the background alone as −1 or +1. The feature is centered and its variation fraction is 1. Each value occurs equally often with and without a pen. Even the best decoder is right only half the time. Which grasp distinctions does the learned encoder preserve on unseen scenes?

### 7.2. Prevention and rescue have different evidence

Before the 13 December announcement, the first SADL version already reported mixed continuation results [27, Appendix D.6, Table 16]. At the native weight of 0.01, matched runs from near-collapsed INTACT checkpoints show macro success moving from 28.917% to 26.500% for seed 0 and from 24.417% to 53.917% for seed 3072. These selected cases support rescue in some conditions. They provide no estimate of a universal rescue rate.

At exactly constant encoder output, both supply terms have zero first derivatives with respect to that output [12, Appendix A.6]. Other terms may still act. SADL also limits its null-space argument to batch-normalized projectors [12, Limitations]. Which claim is at issue here? Preventing collapse in a specified run, rescuing a particular checkpoint and guaranteeing recovery across architectures require different evidence.

## 8. How would a robot video disqualify language models?

Sun predicted that “A new era—the multimodal era—is coming” [1]. He also wrote that “LLMs really are the wrong path” [2]. A multimodal era built around large language models (LLMs) would fulfill the prediction while undermining the verdict. The posts do not say the robot trials settled this question. **If the trials are offered as evidence, what did they measure that distinguishes these two futures?**

### 8.1. A controller can ignore every instruction and score 100%

Keep the starting scene fixed. Independently of every other cue, request either red then blue (RB) or blue then red (BR) with equal probability. Let `G` be the requested order and `Y` the executed order, counting incomplete trials as failures.

**Proposition.** For any policy that ignores the instruction, expected accuracy on the complete order is at most 50%. This bound holds even if both markers reach the cup on every trial.

**Proof.** Ignoring the only informative cue makes `Y` independent of `G`. Hence

```
(3)  Pr(Y = G)
       = ½ [Pr(Y = RB)
          + Pr(Y = BR)]
       ≤ ½
```

The events RB and BR are disjoint. Their probabilities may sum to less than one because a trial can be incomplete. A policy that always completes RB attains the bound and achieves 100% final-state success. Thus even perfect final-state success cannot establish instruction following.

The co-trained take shows cube, marker and letter tasks on Piper. AirPods uses Luna V3 separately [7]. Scene objects can reveal which routine to select. The earlier INTACT shared encoder retained task-specific control heads [18]. Does Zero share the entire policy? Who supplies the task ID, goal or head selection, if any? If Zero has no goal channel, this is a proposed extension. The existing task then offers no test of instruction following.

### 8.2. The proposed alternatives already coexist

PaLM-E uses language models for embodied planning [16]. V-JEPA 2 pairs a predictive visual encoder with an LLM for video questions and uses a separate model for robot planning [5]. LLM-JEPA trains language models with a predictive embedding objective alongside next-token learning [28].

There is a closer test. JEPA-VLA reports that integrating V-JEPA 2 into its OpenVLA-OFT implementation raised mean success across six simulated RoboTwin tasks from 54.8% to 73.5% on clean scenes and 9.3% to 17.7% on randomized ones [29, Table 4]. This comparison adds predictive vision while retaining the language backbone. It establishes compatibility and leaves the marginal value of language open.

**Success without an LLM can refute a claim of necessity on that task.** It cannot tell us the cost or benefit of adding one. If “wrong path” is a forecast, name the objective, horizon and observation that would change your mind. If it is an experimental conclusion, where is the intervention on language?

## 9. Experiments that could change the verdict

### 9.1. Give every policy the same opportunity to recover

In six simulated tasks, Hao et al. [20, Table 1] report 47.0% for a diffusion policy, 59.1% with naive retries and 63.4% with failure-aware retry. The apparent 16.4-point advantage shrinks to 4.3 against the retry baseline. Those figures belong to FAR. The lesson for Zero is to match attempt limits, observation times and deadlines.

Where the first block can run independently of a forecast, compare full training (A) with the prediction loss removed (B) under that same first-block rule. Hold data, remaining losses, randomization and tuning budgets fixed. This avoids asking B to use an untrained predictor. Separately, test online use of forecasts at a fixed checkpoint and observation schedule. Include tuned ACT [15].

Induce misses at random in matched simulator branches. Restrict observations to the ordinary sensors. Comparing only natural misses can give the stronger policy the harder cases. Count all assigned trials, including failed interventions. Report first-pass success, empty trips, time to redirect, retries and unaided completion.

### 9.2. Move the object and control for the moving hand

At 26.5 s in the [letter preview](https://roboparty.github.io/INTACT-Zero/media/previews/jepa_tracking.mp4#t=26.5) [10], a person moves the blue J. By 30 s it has been lifted. Randomize displacement, a matched hand motion without displacement and a static condition. Let `p[m,d]` be unaided placement probability by a fixed deadline and pose tolerance for policy `m` in condition `d`. Test for an extra advantage under displacement in percentage points.

```
(4)  Δ = 100 × [
       (p[A,move] − p[B,move])
     − (p[A,sham] − p[B,sham])
     ]
```

Ten points gained in both conditions gives `Δ = 0`. Report the move advantage and interaction with paired 95% confidence intervals accounting for seeds and layouts. Freeze selection and scoring before testing.

### 9.3. Test the explanation where competing policies disagree

INTACT Appendix A constrains action laws on training support [11]. Two policies can agree there and diverge after an unfamiliar miss. If Zero can evaluate alternative actions [13, 14], branch from held-out states, vary closure time and score its ranking of actual lifts against shuffled actions. A predicted goal under the current policy need not tell us what would happen under a different action. For language, fix the motor policy and compare a small parser, an LLM planner and correct subgoals on randomized orders. Score planning accuracy, execution given a correct plan, total success and latency separately.

## 10. A request for evidence or a correction

**What finding would have stopped you from writing “completely” on 13 December?** Name that failure condition, identify the dated result that excluded it and state the range of tasks or models to which the result applies. This part of the answer requires no source code.

If the result exists but remains private, specify what awaits verification. If it came later, correct the date. If it establishes a narrower result, correct the scope. If the claim has no possible failure condition, withdraw it as a scientific conclusion.

A successful grasp answers one question. A trace of control authority answers another. A controlled comparison can tell us what prediction contributed. **Which piece of evidence, even if all three are supplied, establishes that the original problem is closed?**

## References

\[1\] J. Sun. [Announcement concerning JEPA and the multimodal era](https://x.com/DavidSunok47/status/2132123317746499813). X, 13 Dec 2026.

\[2\] J. Sun. [Reply to Ansh Vivek on the direction of LLM research](https://x.com/DavidSunok47/status/2132133109256913271). X, 13 Dec 2026.

\[3\] J. Sun. [Sim-to-real results and link to INTACT-Zero demonstrations](https://x.com/DavidSunok47/status/2135715950850867289). X, 23 Dec 2026.

\[4\] M. Assran et al. [Self-Supervised Learning from Images with a Joint-Embedding Predictive Architecture](https://arxiv.org/abs/2301.08243v3). arXiv:2301.08243v3, 2023.

\[5\] M. Assran et al. [V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning](https://arxiv.org/abs/2506.09985v1). arXiv:2506.09985v1, 2025.

\[6\] J. Sun. [Clarification of continuous takes and simulation training](https://x.com/DavidSunok47/status/2135726349117804762). X, 23 Dec 2026.

\[7\] RoboParty Lab. [INTACT-Zero project page and archive of robot demonstrations](https://roboparty.github.io/INTACT-Zero/). Project release, 23 Dec 2026.

\[8\] RoboParty Lab. [INTACT-Zero repository, revision d592ca1](https://github.com/Roboparty/INTACT-Zero/tree/d592ca1ab01f3c72c85cf135fb546392b3636644). GitHub, reviewed 26 Dec 2026 UTC.

\[9\] RoboParty Lab. [Upright Whiteboard Marker Insertion](https://roboparty.github.io/INTACT-Zero/media/previews/pen_preview.mp4#t=9,21). Video, pen_preview.mp4, 34.7 s. Analysis window 9–20 s.

\[10\] RoboParty Lab. [JEPA Block Tracking Under Human Perturbation](https://roboparty.github.io/INTACT-Zero/media/previews/jepa_tracking.mp4#t=26.5). Video, jepa_tracking.mp4, 32 s. Analysis window 26.5–30 s.

\[11\] J. Sun et al. [INTACT: Isomorphic Intent-to-Action Learning for Search-Free World Models](https://arxiv.org/html/2607.26056v2). arXiv:2607.26056v2, 3 Dec 2026. Fig. 2, §IV and Appendices A and E.

\[12\] J. Sun et al. [SADL: On the Demand-Supply Geometry of Representation Collapse](https://arxiv.org/html/2611.21596v2). arXiv:2611.21596v2, 17 Dec 2026. Tables 1 and 32C, Limitations, Appendices A.6, D.4 and F.3.

\[13\] Ashore2025LS. [Questions on collapse, physical representations and generalization](https://github.com/Roboparty/INTACT-Zero/issues/1). INTACT-Zero issue 1, in Chinese, 23 Dec 2026 UTC.

\[14\] cnsdqd-dyb and natureofnature. [Questions on ablations, scaling, and generalization, with a proposed counterfactual test](https://github.com/Roboparty/INTACT-Zero/issues/10#issuecomment-8018677644). INTACT-Zero issue 10 and comment, 24 Dec 2026.

\[15\] T. Z. Zhao, V. Kumar, S. Levine and C. Finn. [Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware](https://arxiv.org/abs/2304.13705v1). arXiv:2304.13705v1, 2023.

\[16\] D. Driess et al. [PaLM-E: An Embodied Multimodal Language Model](https://arxiv.org/abs/2303.03378v1). arXiv:2303.03378v1, 2023.

\[17\] RoboParty Lab. [Marker simulation clip and media source](https://github.com/Roboparty/INTACT-Zero/blob/d592ca1ab01f3c72c85cf135fb546392b3636644/assets/js/main.js#L418-L424). INTACT-Zero, revision d592ca1, assets/js/main.js, lines 418–424.

\[18\] ZJU3DV. [INTACT-JEPA reproducibility contract](https://github.com/zju3dv/INTACT-JEPA/blob/69f8a2e96c00417a1df1b321e736d2e2634ebe30/docs/REPRODUCIBILITY.md#L1-L34). GitHub, 69f8a2e, required fields and control heads.

\[19\] D. Kalashnikov et al. [QT-Opt: Scalable Deep Reinforcement Learning for Vision-Based Robotic Manipulation](https://arxiv.org/pdf/1806.10293v3#page=8). arXiv:1806.10293v3, Fig. 4(c–f).

\[20\] H. Hao et al. [FAR: Failure-Aware Retry for Test-Time Recovery and Continual Policy Improvement](https://arxiv.org/html/2607.01111v2). arXiv:2607.01111v2, §§5.1–5.2, Table 1.

\[21\] ZJU3DV. [INTACT paper runtime, inverse query and predictor bypass](https://github.com/zju3dv/INTACT-JEPA/blob/69f8a2e96c00417a1df1b321e736d2e2634ebe30/paper_runtime/jepa.py#L854-L877). GitHub, 69f8a2e, jepa.py, lines 11–17, 797–819, 854–877.

\[22\] M. Clémente et al. [La-JEPA: Compact Robot Policies with Latent World Modeling](https://arxiv.org/html/2611.08156v2). arXiv:2611.08156v2, §4.1, Fig. 3.

\[23\] J. Sun et al. [CLEAR-LeWM v1.0.0 reference evaluation](https://github.com/DavidSunok/CLEAR-LeWM/blob/18275b66b26899ea451ecdfacf4710a7c3062e5c/docs/V1_EVALUATION.md#L1-L28). GitHub, 18275b6, controller definitions, manifests and seeds.

\[24\] J. Sun et al. [CLEAR-LeWM v1.0.0 individual run records](https://github.com/DavidSunok/CLEAR-LeWM/tree/18275b66b26899ea451ecdfacf4710a7c3062e5c/results/v1.0.0/runs). GitHub, 18275b6, all joint INTACT PushT files in results/v1.0.0/runs.

\[25\] InSpatio Team. [InSpatio-R2S2R: An Open-Source Real-to-Sim-to-Real System for Learning Robot Manipulation from Simulation](https://arxiv.org/html/2612.21930v1). arXiv:2612.21930v1, Tables 3 and 5, Appendices C–D.

\[26\] InSpatio Team. [Real-robot counts and test conditions](https://github.com/inspatio/InSpatio-R2S2R/blob/4a076bbc238db27791240d719d78ae33aec5048a/README.md#L45-L61). GitHub, 4a076bb, README, lines 45–61.

\[27\] J. Sun et al. [SADL, first submission](https://arxiv.org/html/2611.21596v1). arXiv:2611.21596v1, 16 Nov 2026, Appendix D.6, Table 16(b).

\[28\] H. Huang, Y. LeCun and R. Balestriero. [LLM-JEPA: Large Language Models Meet Joint Embedding Predictive Architectures](https://arxiv.org/html/2509.14252v2). arXiv:2509.14252v2.

\[29\] S. Miao et al. [JEPA-VLA: Video Predictive Embedding is Needed for VLA Models](https://arxiv.org/html/2602.11832v1). arXiv:2602.11832v1, §4.2, Table 4.

\[30\] INTACT-Zero community. [Discussion of the word “solved” and the merit of the demonstrations](https://github.com/Roboparty/INTACT-Zero/issues/6). GitHub issue 6, in Chinese.

The X entries link to the original posts. We checked the wording against public mirrors of the [13 December thread](https://www.teapawt.org/DavidSunok47/status/2132133109256913271) and the [23 December thread](https://teapawt.net/DavidSunok47/status/2135715950850867289).

## Postscript

An earlier version of this comment appeared as [issue 18](https://github.com/Roboparty/INTACT-Zero/issues/18) in RoboParty’s INTACT-Zero repository. The chronology below concerns the public exchange. The technical argument above would be the same if the thread had stayed open.

| Beijing time (UTC+8), 2026 | Public record |
| --- | --- |
| 25 Dec, 21:28:59–21:29:30 | GitHub recorded 14 locks. Eleven carried the reason `off-topic`, including issue 13 on a failed grasp of the letter E. Three carried `spam`. |
| 25 Dec, 21:33:17–21:33:25 | Issues 6, 10 and 15 were locked as `resolved`. All 17 existing threads were now locked. The [collaborator’s reply to issue 10](https://github.com/Roboparty/INTACT-Zero/issues/10#issuecomment-8067594213) thanked the questioner without answering the requests for ablations or generalization results. |
| 27 Dec, 02:38:27 | Issue 18 was opened. |
| 27 Dec, 07:08:13 | [DavidSunok replied](https://github.com/Roboparty/INTACT-Zero/issues/18#issuecomment-8105868991), “Thank you for the detailed feedback and for your interest in our work!” |
| 27 Dec, 07:08:14 | DavidSunok closed issue 18 as `completed`. The thread remained unlocked when checked. |
| After closure¹ | The issue author asked which questions had been resolved and where the supporting evidence could be found. The indexed page shows the date only. |
| By 27 Dec, 20:01 | The [repository API](https://api.github.com/repos/Roboparty/INTACT-Zero) showed `has_issues: false`. Requests for issues 1, 10 and 18 returned HTTP 410. The repository itself remained public. |

¹ The index dates the follow-up to 27 December, without a clock time. The [event notes and API observations](record/README.md) distinguish events from checks. One second separates the reply from closure. It tells us nothing about reading time. The record identifies neither the person who disabled Issues nor the exact time or motive. [GitHub documents](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/disabling-issues) that previous issues become available again if the feature is re-enabled.

GitHub records `resolved` for the lock on issue 10 and `completed` for the closure of issue 18. The first reply provided no ablation. The second gave no criterion for solving JEPA. What, precisely, had been resolved?

**The repository's issue tracker has been disabled. The scientific issues remain open.**
