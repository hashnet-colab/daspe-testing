# Two hours, four half-hourly closings, netting once over the whole run

All scenarios of the daSPE test together, on one node of Villanova, 7 December 2026, traffic 20:00–22:00 UTC: 1,000 agents trading with each other, 32 named edges, live readings of GPU time and model tokens, five placed kinds of disagreement, frames signed over a tree, the closing object sent to the Co-Tru evidence rail after every period.

## Result

| period | frames | records | second computation | rail grade | edge seq |
|---|---|---|---|---|---|
| 998152 | 14,507,032 | 295,904,091 | EQUAL | PROVEN | 1066 |
| 998153 | 16,046,270 | 361,763,338 | EQUAL | PROVEN | 1067 |
| 998154 | 14,528,971 | 353,523,837 | EQUAL | PROVEN | 1070 |
| 998155 | 11,712,142 | 344,490,807 | EQUAL | PROVEN | 1077 |
| whole test | 56,794,415 | 1,355,682,073 | 4 of 4 | 4 of 4 | |

- The second computation took 300 s, 457 s, 544 s and 498 s per period (about 40–50 GB of signed frames each).
- Highest memory in use at one moment: 349 GB.
- Three of the five placed kinds of disagreement show within this run; the other two surface three periods after the use and show in the [ten-hour run](../six-10h-20261208/).

## Netting once over the whole run (`netting-summary.tsv`, `net_whole.py`)

The input is the gross legs of all four periods (15,960,274 legs), never the per-period net figures.

| | pairs / parties | amount | share of gross |
|---|---|---|---|
| gross legs | 999,045 debtor–creditor pairs | 17,383,042,084,740 | 100 % |
| after bilateral netting | 496,101 pairs | 6,294,984,837,660 | 36.2 % |
| after multilateral netting | 1,026 positions | 5,457,636,123,810 | 31.4 % |

- The positions computed from the gross legs equal, party by party, the positions the books carry at each of the four closings. Their sum is zero.
- The sum of the bills equals the sum of the gross legs.

Amounts are in the accounting unit of the test. Computed net is not executed payment. A sealed closing is not a settlement.

## Files

`watch.log` · `rail.tsv` · `memory-by-kind.tsv` · `netting-summary.tsv` · `net_whole.py` · `SHA256SUMS`. The files per party are shared with the participants of the run.
