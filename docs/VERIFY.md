# Checking a closing from outside

Nobody has to accept the figures of the accounting service on its word. There are three checks, and the reports in this repository carry the material for them.

## 1. The second computation

For every period the verification service recomputes the closing from the signed records and compares the two results. The store's log shows it per period:

```
RECEIVED → CHECKED outcome=EQUAL → FOLDED → KEPT → DELETED
```

`closing_received` and `closing_computed` in the `CHECKED` line are the two results. Raw records are deleted only after `EQUAL`. See `watch.log` in each report.

## 2. The sealed closing

The closing of each period is sent as one object to the Co-Tru evidence rail. `rail.tsv` in each report lists, per period, the closing, the record identifier, the grade and the confirmation. The closing in `rail.tsv` is the same value as `closing_computed` in `watch.log`.

## 3. Netting over the whole run

`net_whole.py` computes the netting once over a whole run from the gross legs of all periods — never from the net figures of single periods — and compares the result with the books:

- the position of every party computed from the gross legs equals the position the accounting service carries at each closing;
- the positions sum to zero;
- the sum of the bills equals the sum of the gross legs.

`netting-summary.tsv` in each report is its output. A participant runs the same script over its own copy of the gross legs:

```bash
python3 net_whole.py LEGS_DIR OUT_DIR
```

The files per party (positions, pairs, bills, kept cases) are shared with the participants of a run.
