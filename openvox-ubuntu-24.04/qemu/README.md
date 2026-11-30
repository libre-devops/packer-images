# openvox-ubuntu-24.04 (qemu)

The latest results from this image's pipeline on `main`, which CI publishes after each run. Measured on 30 November 2026, 22:16 UTC, from commit [`0fd24d0002d5`](https://github.com/libre-devops/packer-images/commit/0fd24d0002d5) in [this run](https://github.com/libre-devops/packer-images/actions/runs/46521196307), whose artifact keeps the HTML pages, JSON and JUnit for 90 days.

| Result | Outcome |
|---|---|
| CIS Level 1 Server score | **88.7%** (321 of 362 rules), at least 85% needed: passed |
| CIS Level 2 Server score | **85.5%** (336 of 393 rules), reported only |
| CIS audit gate | Passed |
| Tools' tests | Passed: 42 passed, 0 failed, 13 skipped |

The scores are OpenSCAP's, with SCAP Security Guide 0.1.82, against the CIS Ubuntu Linux 24.04 LTS Benchmark: the rules passed out of those passed and failed, counting a rule with an exception as failed ([how the score works](https://github.com/libre-devops/packer-images/blob/main/docs/score.md)).

- [The CIS score's report](score.md)
- [The CIS audit](audit.md): the gate's summary, then the report
- [The tools' tests](tests.md)
