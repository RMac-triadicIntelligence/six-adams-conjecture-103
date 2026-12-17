# Source ledger

Checked December 17, 2026. All biological counts come from the catalog. The computations are independent arithmetic based on those counts and public labels.

## Anthropic

[Some algae, protists, ferns, and conifers may have two additional SMC families that form a complex](https://conjectures.claude.com/genome-gazing/103). Claude Conjectures, Genome Gazing, Catalog I, Chapter V, Conjecture XVII, version 1. See also [the program announcement](https://www.anthropic.com/conjectures).

| Location in the entry | Transcribed observation | Local input |
|---|---|---|
| Figure 1c and Figure 4b | K detected in 28 of 44 carrier sets and 1 of 226 controls | [Counts](../data/counts.json) |
| Figure 2a and supporting evidence 1 | 36 paired detections, eight single detections, some genes recovered from genomic DNA | [Counts](../data/counts.json) |
| Supporting evidence 3, inputs | Seven carrier genera of green algae and plants in the original screen | [Counts](../data/counts.json) |
| Data, EukProt v3 | 44 carrier accessions in the order displayed | [ID roster](../data/roster.txt) |
| Figure 4 | Models include a competing contact with SMC4 | Context only |

The entry describes per-proteome outputs. We could verify the ID list and summary figures, but did not obtain the row-level SMC7, SMC8 and K calls together. A match to EukProt metadata tells us what the label says. It does not re-detect the genes.

## EukProt v3

[Project](https://evocellbio.com/eukprot/) · [BUSCO table](https://evocellbio.com/SAGdb/images/EukProtv3.busco.output.txt) · [Local extract](../data/eukprot.csv)

Match the EP identifier before the first underscore in the filename column. Remove the identifier and .fasta suffix to obtain the species label. Preserve the spelling in that table. For the genus label, take the text up to the next underscore. Every roster ID had exactly one matching entry. The extract records percentages for complete, single-copy, duplicated, fragmented and missing markers, and the number of markers. Only the complete percentage is used for the sensitivity table. The audit runs offline from this extract. Independent reproduction of the extraction requires checking the linked source.

## Which repeated names are outside the green-algal and plant screen?

The six species behind three repeated genus labels were checked against NCBI Taxonomy. The small [exclusion table](../data/screen_exclusions.csv) is used only for the tighter bound on the seven screen genera. No rows are dropped from the 44.

| Repeated name | Group | Records checked |
|---|---|---|
| Albugo | Oomycetes | [A. candida](https://www.ncbi.nlm.nih.gov/datasets/taxonomy/65357/) and [A. laibachii](https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id=653948&mode=Info) |
| Saprolegnia | Oomycetes | [S. diclina](https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id=112098&mode=Info) and [S. parasitica](https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id=101203&mode=info) |
| Chrysochromulina | Haptophytes | [C. parva](https://www.ncbi.nlm.nih.gov/datasets/taxonomy/127563/) and [C. tobinii](https://www.ncbi.nlm.nih.gov/datasets/taxonomy/1460289/) |

## Workbench background

[Memory to Contemplation](https://github.com/RMac-triadicIntelligence/Memory_to_Contemplation/blob/main/START_HERE.md) documents earlier six-member simulations. [Relational Transitions](https://github.com/RMac-triadicIntelligence/relational-transitions-v0.1) documents relationship controls. These related projects provide methodological background only. The numerical policies used here came from the December 17 Six Adams exploration experiment. See the [search record](../workbench/README.md).
