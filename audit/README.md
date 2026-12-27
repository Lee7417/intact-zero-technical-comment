# Recounting CLEAR-LeWM v1.0.0 PushT results

Run `python3 recount.py` in this directory to regenerate the four CSV files from [extracts.json](extracts.json). Use Python 3.9 or newer with assertions enabled. No network, simulator or model is required. The extracts retain only the identifiers, checks and outcomes used in this analysis.

For independent verification, obtain the [pinned CLEAR-LeWM tree](https://github.com/DavidSunok/CLEAR-LeWM/tree/18275b66b26899ea451ecdfacf4710a7c3062e5c) and run `python3 recount.py /path/to/CLEAR-LeWM/results/v1.0.0/runs`. This also compares the extracts to the 36 original files and checks both outcome fields. The sources.csv file identifies every original URL. The command writes the CSV tables next to the script.

We paired joint SADL+INTACT Direct and Guarded A on PushT, the task of the historical forward-loss ablation. Within each protocol there are three training seeds, three evaluation seeds and 100 entries per manifest. Each row in [pairs.csv](pairs.csv) matches two separate evaluations. [summary.csv](summary.csv) aggregates them by protocol and training seed. The results are descriptive. Changing solvers changes compute and search together. No score here measures INTACT-Zero, real-robot recovery or the causal effect of a prediction loss.

## Does the same controller win across training seeds?

Each row of [cross_seed.csv](cross_seed.csv) groups three matched pairs from the same recorded start. Within a protocol the script checks that the evaluation seed, manifest digest, pair index, source episode and start step agree across training seeds. The controllers share a runtime checkpoint digest within each training seed. The three training seeds use distinct checkpoints. Moderate and Strict use separate manifests.

Each outcome column indicates which controllers succeeded. A disagreement means exactly one succeeded. A reversal requires a Direct-only success under one training seed and a Guarded-only success under another at the same start. A change from a win to a tie does not qualify.

| Protocol | Starts | Any disagreement | Winner reverses | Only Guarded A succeeds on all three seeds | Only Direct succeeds on all three seeds |
| --- | ---: | ---: | ---: | ---: | ---: |
| Moderate | 300 | 63 | 6 | 1 | 2 |
| Strict | 300 | 118 | 15 | 7 | 5 |

The last three columns count subsets of the starts with a disagreement. For Strict, the 179 disagreements across 900 pairs occur on 118 distinct starts. At evaluation seed 0, pair index 98 (episode 18284, step 16), only Guarded A succeeded for training seeds 3072 and 3073. Only Direct succeeded for seed 3074. These are recorded outcomes for three checkpoints. They do not estimate the probability of a reversal for a new checkpoint.

## 中文说明

运行 `python3 recount.py` 即可离线重算。也可以在命令后加上上述固定版本仓库的 results/v1.0.0/runs 目录，逐项核对 36 份原始记录。sources.csv 列出原始文件，pairs.csv 包含 1,800 行配对结果，summary.csv 按评估方案和训练种子汇总。相同场景会在不同训练种子间重复出现。两种评分方案分别配对，不跨方案对齐。这是对早期仿真评估记录的二次分析，没有运行机器人或测量 Zero 的表现。

[cross_seed.csv](cross_seed.csv) 按起点汇总三组训练种子的配对结果。脚本核对各组的评估种子、测试清单摘要、配对索引、来源回合和起始步。每组内两种控制器使用相同的模型检查点，三组之间的检查点各不相同。

在 Strict 的 900 对记录中，179 次成败不一致分布在 300 个起点中的 118 个。其中 15 个起点出现了胜负反转，即某个训练种子下只有 Direct 成功，另一个种子下只有 Guarded A 成功。另有 7 个起点在三个种子下都只有 Guarded A 成功，5 个起点在三个种子下都只有 Direct 成功。例如评估种子 0、配对索引 98（第 18284 回合，第 16 步），训练种子 3072 和 3073 下均只有 Guarded A 成功，3074 下则只有 Direct 成功。这些记录不能用来估计新检查点的胜负反转概率。

## Source credit

The upstream [CLEAR-LeWM repository](https://github.com/DavidSunok/CLEAR-LeWM/tree/18275b66b26899ea451ecdfacf4710a7c3062e5c) provides the run records under its [MIT license](CLEAR-LeWM-LICENSE.txt). The extracts retain selected fields from those records. The paired and cross-seed tables are derived calculations. We checked every extract against the 36 pinned files on 27 December 2026.
