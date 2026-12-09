# Ten hours with the published edge package: twenty half-hourly closings, netting once over the whole run

The same test as the [ten-hour run of 8 December](../six-10h-20261208/), on one node of Villanova: 1,000 agents trading with each other, 32 named edges, live readings of GPU time and model tokens, placed disagreements, frames signed over a tree, the closing object sent to the Co-Tru evidence rail after every period, the same rate. One thing changed: the provider's readings at Villanova came from the published edge package [`daspe-meter-0.1.0-rc2`](../../edge/daspe-meter-0.1.0-rc2/), unpacked from the public archive after its signature and digest were verified. Traffic ran from 8 December 2026 23:55 UTC to 9 December 09:30 UTC; the first period was shortened.

## Result

| period | frames | records | second computation | seconds | rail grade | edge seq |
|---|---|---|---|---|---|---|
| 998207 | 4,003,106 | 25,665,373 | EQUAL | 54 | PROVEN | 1227 |
| 998208 | 23,432,569 | 139,867,023 | EQUAL | 200 | PROVEN | 1231 |
| 998209 | 23,788,695 | 138,015,539 | EQUAL | 221 | PROVEN | 1238 |
| 998210 | 23,530,200 | 137,236,792 | EQUAL | 243 | PROVEN | 1241 |
| 998211 | 22,215,386 | 137,567,972 | EQUAL | 275 | PROVEN | 1242 |
| 998212 | 22,066,006 | 137,671,972 | EQUAL | 219 | PROVEN | 1243 |
| 998213 | 22,670,047 | 136,623,348 | EQUAL | 202 | PROVEN | 1245 |
| 998214 | 23,897,698 | 138,845,672 | EQUAL | 204 | PROVEN | 1246 |
| 998215 | 24,365,923 | 137,174,969 | EQUAL | 206 | PROVEN | 1249 |
| 998216 | 24,794,637 | 137,935,590 | EQUAL | 206 | PROVEN | 1250 |
| 998217 | 25,687,049 | 138,454,808 | EQUAL | 205 | PROVEN | 1251 |
| 998218 | 25,395,139 | 139,300,527 | EQUAL | 207 | PROVEN | 1254 |
| 998219 | 25,199,222 | 138,414,796 | EQUAL | 205 | PROVEN | 1255 |
| 998220 | 24,658,885 | 138,416,056 | EQUAL | 211 | PROVEN | 1256 |
| 998221 | 25,778,281 | 138,170,366 | EQUAL | 212 | PROVEN | 1257 |
| 998222 | 25,643,153 | 137,778,285 | EQUAL | 213 | PROVEN | 1258 |
| 998223 | 25,396,882 | 137,909,182 | EQUAL | 253 | PROVEN | 1261 |
| 998224 | 24,858,575 | 138,604,028 | EQUAL | 245 | PROVEN | 1262 |
| 998225 | 24,767,972 | 137,148,382 | EQUAL | 268 | PROVEN | 1265 |
| 998226 | 23,730,710 | 133,917,607 | EQUAL | 199 | PROVEN | 1266 |
| whole test | 465,880,135 | 2,644,718,287 | 20 of 20 | | 20 of 20 | |


- Every period: RECEIVED, CHECKED with outcome EQUAL, FOLDED, KEPT, DELETED (`watch.log`). 446 GB of signed frames were deleted over the run, each period only after its EQUAL.
- The second computation took 199–275 s per full period.
- One record was refused in period 998212; the closing of that period is EQUAL.

## The published edge package in the run

- It handed over readings in all twenty periods: GPU time of the model-serving jobs from its own journal of the scheduler's jobs, and input and output tokens of a served model from the service counters.
- Jobs that started during the night were found and read by the package itself.
- Uses with a buyer's side are in the bills; uses recorded by the provider alone are held as unmatched.
- Its process held 19 MB at the start and 31 MB at the end.

## Disagreements

| | What was placed | How it shows |
|---|---|---|
| D1 | the buyer records 29 units, the serving side 30 | the two sides differ |
| D3 | the provider records 10 units, the buyer 7 | the two sides differ |
| D4 | only the provider records the use | unmatched |
| D5 | the buyer records in time, the provider four periods late | unmatched, then matched late |

These four show in the kept cases. The fifth kind, a credit issued by the provider (D2), is shown in the [run of 8 December](../six-10h-20261208/); the published package reads and reports use and does not issue credits.

## Netting once over the whole run (`netting-summary.tsv`, `net_whole.py`)

The input is the gross legs of all twenty periods (79,801,538 legs), never the per-period net figures.

| | pairs / parties | amount | share of gross |
|---|---|---|---|
| gross legs | 999,044 debtor–creditor pairs | 33,374,786,394,272 | 100 % |
| after bilateral netting | 496,770 pairs | 10,829,691,899,132 | 32.4 % |
| after multilateral netting | 1,026 positions | 9,272,828,523,732 | 27.8 % |

- The positions computed from the gross legs equal, party by party, the positions the books carry at each of the twenty closings. Their sum is zero.
- The sum of the bills equals the sum of the gross legs.

Amounts are in the accounting unit of the test. Computed net is not executed payment. A sealed closing is not a settlement.

## Memory (`memory-by-kind.tsv`: time, kind, MB; `centre` is the accounting service, `not_ours` is other work on the node)

| | after 2 h | after 5 h | at the end |
|---|---|---|---|
| accounting service (six parts) | 57 GB | 64 GB | 67 GB |
| second computation (six parts) | 50 GB | 59 GB | 67 GB |
| edge processes of the test | 27 GB | 64 GB | 118 GB |

The highest sum at one moment was 272 GB.

## Files

`watch.log` · `rail.tsv` · `memory-by-kind.tsv` · `netting-summary.tsv` · `net_whole.py` · `SHA256SUMS`. The files per party are shared with the participants of the run.
