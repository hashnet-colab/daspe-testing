# The edge and the meter

## What the edge is

The edge is the one component of daSPE that runs inside a participating company. There is one per company. It does three things:

1. takes each reading of use from the company's own meter;
2. writes it as a record and signs it with the company's key;
3. sends the signed records, grouped in signed frames, to the daSPE accounting service.

Both sides of a use run an edge. The provider records what it delivered, the customer records what it received, and neither sees the other's record before the closing.

## Where it runs

The edge runs on a machine of the company in one of three editions: as a user service on Linux, as a container on Docker, or on Kubernetes. It needs an outgoing connection to the daSPE accounting service and no incoming one. Its data volume is kept separately from the container, so that the container can be replaced without losing records.

## How a company receives it

The edge package is issued by the daSPE operator to each participating company together with the company's identity ([Onboarding](ONBOARDING.md), step 3). The package is pinned: every release has a manifest of checksums, and the participant checks the package against it before starting.

The current package is [daSPE meter 0.1.0-rc2](../edge/daspe-meter-0.1.0-rc2/), a release candidate tested on Linux/amd64. It is signed; the participant checks the archive's digest and signature before use and compares the key's fingerprint with the one received at onboarding.

## A reading

A meter hands the edge one reading per use and period. Readings are tab-separated text. These are the fields used in the test runs:

| Field | Meaning | Example |
|---|---|---|
| `period` | the half-hourly period of the use | `998157` |
| `service` | the offer that was used | `villanova-gpu-time` |
| `buyer` | the customer's identity | the identity issued at onboarding |
| `use` | an identifier of the use that both sides can derive | `villanova-gpu-time:<job>:<period>` |
| `side` | who is recording: `provider` or `consumer` | `provider` |
| `quantity` | how much | `1800` |
| `unit` | in which unit | `GPU-second` |
| `read_from` | where the reading comes from | `scheduler account, job <job>` |

The two sides match when they name the same use with the same quantity. They do not need to share a meter.

## Two meters that share nothing

The test runs give the plainest example. For GPU time at Villanova, the provider's reading came from the scheduler's account of each job, and the customer's reading came from the customer's own meter watching its processes and GPU cards. The two meters share nothing, and both state whole GPU-seconds for the same jobs. Token counts of a served model came from the running service's counters.

In the ten-hour run these live readings arrived in all twenty periods, for four model-serving jobs. Where a provider credited part of a period afterwards, the credit entered as a new record in a later period; nothing already recorded was changed.

## What the edge does not do

It does not decide prices, net obligations or settle anything. It records and signs. The content of a company's records stays with the company.
