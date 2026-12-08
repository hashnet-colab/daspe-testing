# daSPE meter 0.1.0-rc2 — the edge package

Release candidate of the edge described in [The edge and the meter](../../docs/EDGE.md): it takes readings from a
company's own meter, signs each as a record with the company's key and sends signed frames to the daSPE accounting
service. It also brings the company's statements back after each closing.

| | |
|---|---|
| Archive | `daspe-meter-0.1.0-rc2.tar.gz` |
| SHA-256 | `9856c4476c567720ccfa8dfc284c84f45c8913e3e36c5af886878aac35df0d61` |
| Signed by | the daSPE meter release key, Ed25519, fingerprint `SHA256:t9wx5CiZWu3RBZeqExfNDDAM5RS96D47EvdaOrMB/Fo` |
| Platform | tested on Linux/amd64; arm64 is not tested |
| Needs | Python 3.10 or newer with the package `cryptography`, or Docker, or Kubernetes |

## Check it before use

Download the five files of this folder into one directory and run:

```
sh verify.sh daspe-meter-0.1.0-rc2.tar.gz release-signers 9856c4476c567720ccfa8dfc284c84f45c8913e3e36c5af886878aac35df0d61
```

It answers `VERIFIED ... signed by SHA256:t9wx5CiZWu3RBZeqExfNDDAM5RS96D47EvdaOrMB/Fo` when the archive has this digest
and carries the release key's signature, and fails otherwise. `verify.sh` uses `ssh-keygen` (OpenSSH 8.1 or newer) and
`sha256sum` or `shasum`. Compare the fingerprint with the one you received at onboarding; that comparison is what ties
the key to the daSPE operator.

Inside the archive, `SHA256SUMS` lists every file of the package.

## Three editions, one module

| Edition | Where | Start |
|---|---|---|
| Native | a Linux user account, no root, as `systemd --user` services | `sh editions/native/install.sh --python /path/to/python3`, then the steps printed at the head of that script |
| Docker | one container, read-only, state on a volume | `editions/docker/Dockerfile` and `compose.yaml`; the base image is named by digest and the wheels by hash |
| Kubernetes | one pod with a persistent volume | `editions/kubernetes/daspe-meter.yaml` |

In each edition the company puts five files beside the edge: `meter.conf`, `parties.tsv`, `offers.tsv`, the accounting
service's public key `centre.pub`, and an executable `readings` that prints the company's readings. `prepare` makes the
company's key on the company's machine and prints the public half, which the company hands to the daSPE operator
([Onboarding](../../docs/ONBOARDING.md)). The private half never leaves the machine. The edge needs an outgoing
connection only.

Two reading adapters are included: `slurm_reading` for GPU time from a Slurm scheduler's account of each job, and
`token_reading` for token counts from a served model's counters. Any other meter works by printing the reading line
described in [The edge and the meter](../../docs/EDGE.md).

## Units

A reading must be in the unit the offer names; a reading in another unit is refused at the edge as `WRONG_UNIT` and
nothing of it is sent. GPU time offered in GPU-minutes is counted in started minutes per job: 59 s and 60 s are one
minute, 61 s is two.

## What was tested before this release

| Test | Result |
|---|---|
| Installed native edition, two edges as user services, eight half-hourly periods | every closing as expected; a killed service was restarted by the service manager; a stopped service took its waiting readings when started again; 10 to 11 MB of memory an edge |
| A full run next to 1,000 agents and 32 named edges, the readings coming from the two adapters, four periods | each period equal on the second computation (293 to 348 million records a period) and each closing PROVEN on the Co-Tru evidence rail |
| A finished GPU job read after the scheduler no longer knew it | read from the edge's own journal as 2 GPU-minutes, equal to the customer's reading, and billed |
| A receipt lost on the way and the edge killed | the reading booked once |
| A key that is not in the roster | refused, nothing booked |
| The archive rebuilt on two machines under three locales | one digest |

A reading that only one side reports is kept as unmatched and is not billed.
