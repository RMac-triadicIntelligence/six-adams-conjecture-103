# What the workbench did

The question and counts were supplied to a numerical search. Six simulated learners explored integer tables consistent with the counts. They did not read the catalog, assign genes to species, inspect sequences or propose the ring. The lower bounds in the main analysis follow from the counts and metadata independently of the learners.

## Search record

The #103 run reused six saved policies from the December 17, 2026 Six Adams exploration experiment. A numerical adapter mapped action indices to moves that reallocate counts. A new table earned a point, with another point for extending the observed range. Each worker started at (24, 2, 2, 2, 2). Its 32 moves used private feedback. The six paths were combined only after the run. Each arm had 96 suites, two starting histories and six seats. All runs used the same biological input.

The [compressed CSV](visited.csv.gz) is the projection of the six numerical logs onto seat, suite, history, mode, step and the five count cells. There are 147,456 transitions and 4,608 step-zero records. The five counts are K-positive pairs, K-positive SMC7-only, K-positive SMC8-only, K-negative SMC7-only and K-negative SMC8-only. The remaining pair count is 36 minus the first cell. Column names use 7 and 8 for the corresponding singleton classes.

The audit checks every table for feasibility, all starts and step sequences, and recomputes coverage. The [source digests](trace_digests.txt) identify the uncompressed original full logs for comparison with the research archive. These differ from the hash of the reduced CSV. The training archive SHA-256 is `06200e27fb1ef0a3c32bd49fe45a26f42c52feaeb08e81dca108309eac4f6a87`. This release includes the numerical trace needed to verify coverage. It omits the original training environment and policy state, so it cannot regenerate the policies or replay the original decision process from scratch.

## Results

A hit means that a run visited both possible endpoints, k = 20 and k = 28. A pooled hit means the six workers between them visited both. The last column reports the union of the visited tables in suite 0, mixed start, including the initial state.

| Search | Individual hits / 1,152 | Pooled hits / 192 | Example tables / 165 |
|---|---:|---:|---:|
| Six Adams | 900 | 192 | 104 |
| Fixed 10% switching | 772 | 192 | 100 |
| Uniform random moves | 1,117 | 192 | 92 |
| Neutral starting estimates | 531 | 189 | 110 |

All four pooled examples covered all nine k values. Uniform random moves found both endpoints more often than the learned policy in individual runs. Coverage of feasible alternatives cannot identify which one nature selected. The runs provide no additional biological observations.

[Recomputed CSV](../results/workbench.csv) · [All possible tables](../results/tables.csv)
