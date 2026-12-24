# openvox-rhel-9 (qemu)

The latest results from this image's pipeline on `main`, which CI publishes after each run. Measured on 24 December 2026, 01:49 UTC, from commit [`207185b96644`](https://github.com/libre-devops/packer-images/commit/207185b96644) in [this run](https://github.com/libre-devops/packer-images/actions/runs/51482115692), whose artifact keeps the HTML pages, JSON and JUnit for 90 days.

| Result | Outcome |
|---|---|
| CIS Level 1 Server score | **89.7%** (243 of 271 rules), at least 85% needed: passed |
| CIS Level 2 Server score | **73.6%** (270 of 367 rules), reported only |
| CIS audit gate | Passed |
| Tools' tests | Failed: 45 passed, 1 failed, 9 skipped |

The scores are OpenSCAP's, with SCAP Security Guide 0.1.82, against the CIS AlmaLinux OS 9 Benchmark: the rules passed out of those passed and failed, counting a rule with an exception as failed ([how the score works](https://github.com/libre-devops/packer-images/blob/main/docs/score.md)).

- [The CIS score's report](score.md)
- [The CIS audit](audit.md): the gate's summary, then the report
- [The tools' tests](tests.md)
