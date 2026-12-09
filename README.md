# daSPE testing

daSPE is an AI and data space in which independent European providers reach a customer as one service. Every use is metered where it happens, by the provider and by the customer. Every half hour the obligations between all parties are closed, recomputed by a separate verification service and sealed on the Co-Tru evidence rail. The customer receives one bill for the whole service, and any closing can be checked from outside.

This repository is for companies that take part in daSPE testing. It holds what a participant needs to connect — the process, the onboarding steps, the edge, the connection of AI agents — and the reports of the test runs.

![The whole process](figures/daspe-whole-process.png)

## The parts

| Part | What it is |
|---|---|
| **Agent** | Software that acts for a buyer or a seller. It is bound to the company that owns it and works under a mandate with explicit ceilings. |
| **Door** | The entry for every order. It asks three things in this order: the agent's Mission Passport (is this agent of this company in force), the 1GUARD policy decision (does the mandate cover this action), the Mission Visa (scope, time window, budget). A refusal is a signed record and admits nothing. |
| **Service and its meter** | What a provider delivers — a served model, GPU or CPU time, storage, connectivity, an application workload — and the meter that already measures it. |
| **Edge** | One per company, run by the company. It records each use at its source, signs the record and sends signed frames. The provider and the customer each record their own side of the same use. The content of a record stays with its owner. |
| **daSPE accounting service** | Every half hour it matches the two sides of each use, computes what each party owes, carries each party's position forward and writes the bills. |
| **Verification service** | A separate store that recomputes each closed period from the signed records. Raw records of a period are deleted only when its result is equal to the closing. |
| **Co-Tru evidence rail** | Receives the closing of each period as one sealed object. The grade of a closing rises from RECEIVED to SEALED to PROVEN. |
| **Kept cases** | Where the two sides differ, one side is missing or one side is late, the case is kept with its signed records for review by the Chamber, an independent body with its own rulebook. |
| **Outside verifier** | Anyone who holds the sealed closings and the published rules can check a closing without access to any company's records. |

## Measured

| | Two-hour run | Ten-hour run |
|---|---|---|
| Half-hourly closings | 4 | 20 |
| Named edges / agents | 32 / 1,000 | 32 / 1,000 |
| Signed records | 1,355,682,073 | 2,717,792,592 |
| Rate | about 188,000 records per second | about 79,000 records per second in full periods |
| Second computation equal to the closing | 4 of 4 | 20 of 20 |
| Closings PROVEN on the evidence rail | 4 of 4 | 20 of 20 |
| Remaining after multilateral netting | 31.4 % of gross obligations | 31.6 % of gross obligations |
| Positions equal to the books, summing to zero | 1,026 of 1,026 parties | 1,026 of 1,026 parties |

Reports: [two-hour run](reports/six-2h-20261207/) · [ten-hour run](reports/six-10h-20261208/) · [ten-hour run with the published edge package](reports/six-10h-meter-20261209/) (9 December: 20 of 20 closings equal and proven, 2.64 billion signed records, 27.8 % of gross obligations after multilateral netting).

Computed net obligations are not executed payment. A sealed closing is evidence of what was closed, not a settlement.

## The next phase

Participating companies exchange real data and run CPU and GPU workloads for one another for at least one month. A company sends data and a processing request to another company as part of an existing business process. The provider runs the workload and returns a result that the customer uses in its day-to-day operations. Each company uses its own edge to meter its side of the exchange, and daSPE reconciles the readings for billing.

## For a participant

1. [Onboarding, step by step](docs/ONBOARDING.md)
2. [The edge and the meter](docs/EDGE.md) · [edge package 0.1.0-rc2](edge/daspe-meter-0.1.0-rc2/)
3. [Connecting AI agents](docs/AGENTS.md)
4. [Checking a closing from outside](docs/VERIFY.md)
