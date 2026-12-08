# Ten hours, twenty half-hourly closings, netting once over the whole run

All scenarios of the daSPE test together, on one node of Villanova: 1,000 agents trading with each other, 32 named edges, live readings of GPU time and model tokens, five placed kinds of disagreement, frames signed over a tree, the closing object sent to the Co-Tru evidence rail after every period. Traffic ran from 7 December 2026 22:59 UTC to 8 December 08:30 UTC, about 9 hours 31 minutes; the first period was shortened. The rate was set to 40 % of the two-hour run.

## Result

| period | frames | records | second computation | seconds | rail grade | edge seq |
|---|---|---|---|---|---|---|
| 998157 | 1,818,251 | 13,004,165 | EQUAL | 48 | PROVEN | 1086 |
| 998158 | 25,073,246 | 144,450,350 | EQUAL | 253 | PROVEN | 1087 |
| 998159 | 25,820,361 | 143,408,595 | EQUAL | 236 | PROVEN | 1088 |
| 998160 | 27,538,934 | 141,377,969 | EQUAL | 252 | PROVEN | 1089 |
| 998161 | 26,600,739 | 141,449,389 | EQUAL | 233 | PROVEN | 1090 |
| 998162 | 26,304,816 | 141,536,682 | EQUAL | 270 | PROVEN | 1094 |
| 998163 | 26,336,400 | 141,562,353 | EQUAL | 226 | PROVEN | 1095 |
| 998164 | 26,362,630 | 142,636,019 | EQUAL | 248 | PROVEN | 1098 |
| 998165 | 26,107,122 | 140,729,302 | EQUAL | 247 | PROVEN | 1099 |
| 998166 | 25,127,808 | 142,098,204 | EQUAL | 270 | PROVEN | 1100 |
| 998167 | 24,647,913 | 144,316,590 | EQUAL | 268 | PROVEN | 1101 |
| 998168 | 25,070,893 | 143,688,821 | EQUAL | 282 | PROVEN | 1102 |
| 998169 | 24,397,088 | 142,427,763 | EQUAL | 275 | PROVEN | 1105 |
| 998170 | 24,550,909 | 143,275,698 | EQUAL | 280 | PROVEN | 1106 |
| 998171 | 24,549,318 | 144,282,849 | EQUAL | 274 | PROVEN | 1107 |
| 998172 | 24,382,814 | 142,697,567 | EQUAL | 224 | PROVEN | 1110 |
| 998173 | 24,161,771 | 141,846,352 | EQUAL | 227 | PROVEN | 1111 |
| 998174 | 24,354,092 | 143,007,354 | EQUAL | 234 | PROVEN | 1112 |
| 998175 | 23,872,575 | 140,845,206 | EQUAL | 245 | PROVEN | 1113 |
| 998176 | 23,639,926 | 139,151,364 | EQUAL | 204 | PROVEN | 1114 |
| whole test | 480,717,606 | 2,717,792,592 | 20 of 20 | | 20 of 20 | |

- Every period: RECEIVED, CHECKED with outcome EQUAL, FOLDED, KEPT, DELETED (`watch.log`). 458 GB of signed frames were deleted over the run, each period only after its EQUAL.
- The second computation took 204–282 s per full period.
- One record was refused in period 998162; the closing of that period is EQUAL.
- Live readings arrived in all twenty periods: GPU time of four model-serving jobs, from the scheduler account and from the buyer's own meter, and input and output tokens of a served model from the service counters.

## Disagreements

| | What was placed | How it shows |
|---|---|---|
| D1 | the buyer records 28 units, the serving side 29 | the two sides differ |
| D2 | the provider credits half of a period's GPU time | a credit record in a later period |
| D3 | the provider records 10 units, the buyer 7 | the two sides differ |
| D4 | only the provider records the use | unmatched |
| D5 | the buyer records in time, the provider four periods late | unmatched, then matched late |

All five show in the kept cases.

## Netting once over the whole run (`netting-summary.tsv`, `net_whole.py`)

The input is the gross legs of all twenty periods (79,801,829 legs), never the per-period net figures.

| | pairs / parties | amount | share of gross |
|---|---|---|---|
| gross legs | 999,045 debtor–creditor pairs | 34,928,174,780,104 | 100 % |
| after bilateral netting | 497,465 pairs | 12,697,713,589,104 | 36.4 % |
| after multilateral netting | 1,026 positions | 11,020,833,882,804 | 31.6 % |

- The positions computed from the gross legs equal, party by party, the positions the books carry at each of the twenty closings. Their sum is zero.
- The sum of the bills equals the sum of the gross legs.

Amounts are in the accounting unit of the test. Computed net is not executed payment. A sealed closing is not a settlement.

## Memory (`memory-by-kind.tsv`: time, accounting service MB, second computation MB, edge processes MB, other MB)

| | after 2 h | after 5 h | at the end |
|---|---|---|---|
| accounting service (six parts) | 65 GB | 68 GB | 70 GB |
| second computation (six parts) | 52 GB | 60 GB | 68 GB |
| edge processes (40) | 27 GB | 68 GB | 127 GB |

The highest sum at one moment was 280 GB. The accounting service keeps a window of three periods and stays nearly level once it is full.

## Next steps

Ten hours at the full rate, then longer runs; edge processes whose memory stays level for any duration; one bill per customer written by the accounting service itself; the first real workloads between participating companies.

## Files

`watch.log` · `rail.tsv` · `memory-by-kind.tsv` · `netting-summary.tsv` · `net_whole.py` · `SHA256SUMS`. The files per party are shared with the participants of the run.
