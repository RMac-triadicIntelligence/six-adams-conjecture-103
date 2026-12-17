# Proof, assumptions and ways the result could change

## Three separate questions

A joint call here means that the same record has detections of SMC7, SMC8 and a kleisin-like candidate, K. A record is an EukProt gene set. We do not assume simultaneous expression, localization, direct binding, shared ancestry or a closed ring.

| Question | Evidence needed | What follows |
|---|---|---|
| How widely is K distributed within carriers? | The 28 K calls lie on the listed 44 IDs | At least 18 genus labels, because 17 labels hold at most 27 rows. This result does not use the pair count. |
| How many rows have all three calls? | The 36 pairs and 28 K calls refer to the same roster | Between 20 and 28 inclusive, spanning at least 10 genus labels. |
| Does K favor pairs over singletons? | Aligned, comparable calls and the actual overlap | The direction changes at 23. The margins alone leave both directions possible. |

## Why the bounds are sharp for these inputs

Let P be the set of 36 paired records, and B the set of 28 K-positive records among the 44 carriers. The size of the union is at most 44. Thus the intersection has size at least 36 + 28 − 44 = 20 and at most 28. Every integer k between these limits works. Assign K to k pairs and to 28 − k of the eight singletons. The extremes put K on all eight or none of those singletons.

For a given k, the four singleton cells count K-positive SMC7-only and SMC8-only records, then K-negative SMC7-only and SMC8-only records. They split totals of 28 − k and k − 20. If the singleton split by SMC identity is unconstrained, that gives (29 − k)(k − 19) tables. Their sum over k is 165. There are just nine possible overlaps. Tables are possible allocations, without probability weights. Further data could rule some out.

The rate gap is k/36 − (28 − k)/8. It is positive precisely when 44k > 1008. At k = 23 the gap is 1/72. The 1/226 K finding in the control group addresses the wider comparison of any SMC detection versus neither. It does not settle the narrower comparison.

## Counting distinct names

Sort the [label counts](../results/labels.csv) in decreasing order. For any number of labels, the largest possible capacity is the corresponding prefix sum. Replacing a selected label with a larger omitted label can only increase capacity. Nine labels have space for 19 rows and ten have space for 20. Filling the largest ten realizes the lower bound using only these margins. The code also counts subsets by size and number of labels using dynamic programming. For every subset size, it checks that the total equals the binomial coefficient and that the minimum agrees with the prefix calculation.

### Which calls must lie outside the discovery screen?

The exploratory screen compared seven carrier genera of green algae and plants with 18 noncarrier genera. We examine the seven carrier genera only. Any seven labels can contain at most 6 + 3 + 2 + 2 + 2 + 1 + 1 = 17 records. That guarantees at least three joint calls beyond any seven names. A second calculation uses the taxonomic scope of the screen.

Of the five repeated labels, *Albugo* and *Saprolegnia* are oomycetes. *Chrysochromulina* is a haptophyte. Excluding just these three from eligibility leaves at most 6 + 3 + 1 + 1 + 1 + 1 + 1 = 14 rows in seven eligible names. All other labels are allowed, even when they also fall outside the screen’s taxonomic scope. That deliberately generous capacity leaves at least **six joint calls** and **14 K calls** beyond the seven carrier genera. See [taxonomy checks](sources.md) and [bound table](../results/bounds.csv).

This assumes each screen genus maps to at most one raw roster label and the source uses green algae and plants in the usual taxonomic sense. Synonyms or changes of classification could break that assumption. The calculation does not identify those seven names or certify an independent replication set. Rows outside the screen can still be related or have influenced other parts of the analysis.

## Sensitivity

- **Roster mismatch.** If up to m of the 36 pair calls lie outside the listed K roster, the minimum overlap on that roster falls to max(0, 20 − m). The calculation still assumes all 28 K calls belong to that roster. The original pair-versus-singleton contrast would need a fresh matched table. [Alignment results](../results/alignment.csv)
- **Completeness.** BUSCO measures the fraction of 255 benchmark genes scored complete. At an illustrative 70% threshold, 32 records remain. If all 12 excluded rows carried the trio, at least eight trios across at least three labels remain. At 80%, 22 rows remain and the margins guarantee no positive minimum. Zero here means no guarantee. The actual count may be higher. These cutoffs were chosen for sensitivity analysis after seeing the data. [Completeness results](../results/completeness.csv)
- **Detection stage.** Use compatible stages when comparing detection rates. The overlap argument can combine different kinds of call on the same record. It does not turn DNA recovery into protein-level evidence. Later DNA searches, a 118-genus analysis, and the wider protein collection have different denominators and are excluded.
- **Structure.** Figure 4 reports the candidate bridge’s C terminus near SMC4 in 56 modeled cases and SMC7 in 20. These are counts, correcting percentage labels in an earlier working draft. The alternative partner remains unresolved. Neither these models nor the count bounds establish a physical ring.

## What would resolve the uncertainty?

The [blank worksheet](../data/calls_template.csv) uses one row per catalog identifier. Keep the pre-recovery SMC calls separate from the calls including DNA recovery. For any returned data, record the source, stage and call definitions. Use 1 for detected, 0 for a scored nondetection and NA for unknown. Blank cells in the template carry no biological information. The roster check should precede calculation of the actual k. With a different roster or incompatible calls, report those differences before comparing rates.
