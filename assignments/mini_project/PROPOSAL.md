# Project proposal (show your instructor on Sunday before 5:00)

**Team:** Individual implementation
**Question (one sentence):** How do property size, location, and furnishing relate to house prices?
**Why it matters (one sentence):** A clean model-ready table can support more consistent property
pricing and listing comparisons.

| Source | Link | Licence | Rows | How it joins to the others |
| --- | --- | --- | --- | --- |
| Listings | Local synthetic dataset derived from assignment house data | Educational/synthetic | 12,000 | Joins to cities on city |
| City metadata | Local city summary table | Educational/synthetic | 5 | Provides population and region |
| | | | | |

**Target for Module 3** (what a model could predict, and why that's useful): Predict `price_pkr`
for a listing; the result could help buyers and sellers establish a comparable price range.

**Risks** (missing data, size, licence, anything you're unsure about): Some synthetic values may
not represent real market distributions, and the 12,000 rows are repeated with controlled variation.

**Who builds what:**
