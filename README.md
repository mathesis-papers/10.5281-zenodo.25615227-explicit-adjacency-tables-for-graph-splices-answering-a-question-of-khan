# Explicit adjacency tables for graph splices: answering a question of Khan, Hayat and Haidar

**Authors:** Haobo Ma, Wenlin Zhang

We answer the splice question of Khan, Hayat and Haidar (arXiv:2612.29991v1, §9, p. 30) for every positive integer k by testing both possible adjacencies to the shared root. A rooted table of at most 7(k+1)^5 rows determines the full k-adjacency table. Grouping rows by their root counts gives a binary merge in O((k+1)^7) operations. The method extends to gluing along a fixed labelled induced subgraph. For locating domination we give a family on which the formula of Darmaji and Saputro overestimates the minimum by an arbitrarily large amount.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25615228](https://doi.org/10.5281/zenodo.25615228)
- Concept DOI: [https://doi.org/10.5281/zenodo.25615227](https://doi.org/10.5281/zenodo.25615227)
- License: CC-BY-4.0
- Version: 1
- Mathesis record: [adjacency-tables-for-graph-splices](https://mathesis-omega-research.apps.chrono-ai.fun/papers/adjacency-tables-for-graph-splices?version=1)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Explicit adjacency tables for graph splices: answering a question of Khan, Hayat and Haidar. Mathesis, version 1. https://doi.org/10.5281/zenodo.25615228

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/ce712dbc81ea7a736bd72788ef6d9a3521a900d6/D5/S3/Combinatorics/Graph/Distances/SpliceAdjacencyTable.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/ce712dbc81ea7a736bd72788ef6d9a3521a900d6/D5/S3/Combinatorics/Graph/Distances/SpliceAdjacencyTable.lean) | No public receipt |
| Proposition (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/ce712dbc81ea7a736bd72788ef6d9a3521a900d6/D5/S3/Combinatorics/Graph/Distances/SpliceAdjacencyTable.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
