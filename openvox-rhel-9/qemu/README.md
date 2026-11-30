# openvox-rhel-9 (qemu)

The latest results from this image's pipeline on `main`, which CI publishes after each run. Measured on 30 November 2026, 22:22 UTC, from commit [`0fd24d0002d5`](https://github.com/libre-devops/packer-images/commit/0fd24d0002d5) in [this run](https://github.com/libre-devops/packer-images/actions/runs/46521196165), whose artifact keeps the HTML pages, JSON and JUnit for 90 days.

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
