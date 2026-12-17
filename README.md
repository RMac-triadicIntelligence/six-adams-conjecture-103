# Six Adams on Claude Conjectures #103

**How many records must contain SMC7, SMC8 and their proposed bridge?**

Rusty Williams McMurray · Independent computational analysis · December 17, 2026

[Anthropic’s original entry](https://conjectures.claude.com/genome-gazing/103) · [Proof and limits](docs/analysis.md) · [Sources](docs/sources.md) · [Six Adams results](workbench/README.md)

Anthropic proposes that two chromosome proteins, SMC7 and SMC8, may form a ring with a third, kleisin-like protein. Call that candidate bridge **K**. We asked how widely the three candidates must occur together, even without knowing which individual records carry them.

**If the published summaries refer to the same 44 listed EukProt records, at least 20 records must have all three calls. Those records must span at least 10 genus labels.** Sequence detections alone cannot tell us whether the proteins physically assemble.

![Of 44 records, 36 have both SMCs and 28 have K. At least 20 must overlap. The nine most frequent genus labels hold only 19 records.](docs/overlap.svg)

## What follows from the counts

1. **At most eight K calls can fall outside the pair.** The catalog reports 36 records with both SMCs and eight with just one. Even if all eight singletons have K, at least 20 of the 28 K calls remain among pairs.
2. **Nine genus names cannot hold 20 records.** The five repeated names occur 6, 3, 2, 2 and 2 times. Every other name occurs once. The nine largest groups can hold only 19 records. We counted the first word of each EukProt label. These names do not tell us how many times the traits evolved.
3. **At least six triple calls fall beyond the original seven carrier genera under an additional naming assumption.** The discovery screen used seven carrier genera of green algae and plants. Three repeated names in the roster belong to other groups. Under consistent genus names, the seven can hold at most 14 records. Even if we drop that taxonomic restriction, any seven names can hold only 17.

The main assumption matters. Figure 2a counts some SMC genes recovered from genomic DNA. Figure 1c reports the K screen in predicted proteomes. The [44 IDs](data/roster.txt) are the published carrier list. We have not verified a row-by-row join of both screens. If one paired record falls outside the K roster, the guarantee falls to 19 records and nine labels. [See all sensitivity checks](results/alignment.csv).

## The one number that would change the answer

Is K more common where **both** SMCs were detected than where **only one** was detected? Let **k** count the paired records with K. Assuming aligned rows and comparable calls, both of these possibilities fit the reported totals.

| Possible k | K among pairs | K among singletons | Higher rate |
|---|---:|---:|---|
| 22 | 22/36 = 61.11% | 6/8 = 75.00% | Singletons |
| 23 | 23/36 = 63.89% | 5/8 = 62.50% | Pairs |

The comparison changes direction at **23**. The difference there is only 1.39 percentage points. This threshold describes the sign of a difference. It carries no claim of statistical significance. [All nine possibilities](results/overlaps.csv)

> **Question for Anthropic’s molecular biology team**
>
> Do Figures 1c and 2a use the same 44 EukProt IDs? Of the 36 records with both SMCs, how many also have K? A table showing the calls before and after DNA recovery, with missing calls identified, would settle the count and clarify which comparison is fair.

## Reproduce the audit

From the repository root, run these commands with Python 3.10 or later. The audit uses the standard library and runs offline. Tested on Python 3.12.16.

```sh
python3 -I -B audit.py
python3 -I -B -m unittest discover -s tests -v
```

The first command checks all seven saved result tables, including every recorded state in the six-member searches and controls. The tests check the mathematical bounds on small examples, compare them with a second calculation and exercise invalid inputs. To regenerate the result tables, run `python3 -I -B audit.py --write`.

## What the six Adams contributed

The six saved learning policies explored possible count tables. Their combined first example visited all nine possible values of k. Exact enumeration then established the bounds. A uniform random control also covered the endpoints in all 192 pooled runs. These results support the calculation without establishing a special search advantage. The [workbench record](workbench/README.md) distinguishes reproduced calculations from archived search results.

## Credit and status

Research question, direction and Six Adams workbench by **Rusty Williams McMurray**. ChatGPT assisted with the numerical adaptation, public metadata comparison, code and writing. Anthropic originated the biological conjecture. EukProt supplies the source labels and completeness estimates. This analysis is independent, with no claim of affiliation, endorsement, priority or experimental validation.

The catalog URL uses **103**. Its printed location is **Genome Gazing, Catalog I, Chapter V, Conjecture XVII**, version 1. Use the [direct entry link](https://conjectures.claude.com/genome-gazing/103) when citing it.
