# The CIS score

Every test scores the image against CIS twice, and reports both the way the tools' own tests are reported, through [`ansible-role-test-results-report`](https://github.com/libre-devops/ansible-role-test-results-report): an HTML page, Markdown for the job summary, JSON and JUnit.

| Report | What it measures | Who wrote the checks | What fails the test |
|---|---|---|---|
| The CIS audit, `audit/report/` | Each CIS control the lockdown role applies, by the role's own audit content (goss) | ansible-lockdown, who also wrote the remediation | A failure no entry in [`exceptions.yml`](../exceptions.yml) covers, judged by the gate (`images.py gate`), which also fails an entry whose control passes or is past its review date |
| The CIS score, `score/report/` | Every rule in the CIS Level 1 and Level 2 Server profiles, by OpenSCAP | ComplianceAsCode's SCAP Security Guide (SSG), independent of ansible-lockdown | A Level 1 Server score below 85% |

The audit says whether the image does what the hardening profile decided. The score says how the image measures against CIS by someone else's reading of the benchmark, so a gap the lockdown role and its own audit share would show up there.

## How the score works

After the audit, and before the tools' checks write anything to the test user's home, the test installs OpenSCAP from the distribution's own packages (`openscap-scanner`) on the throwaway test VM, never in an image. It copies in SSG's datastream for the VM's distribution and evaluates two profiles:

| Distribution | SSG product | Level 1 Server | Level 2 Server | Benchmark |
|---|---|---|---|---|
| AlmaLinux 9 (`rhel-9` under QEMU) | `almalinux9` | `cis_server_l1` | `cis` | CIS AlmaLinux OS 9 v2.0.0 |
| RHEL 9 (`rhel-9` on Azure) | `rhel9` | `cis_server_l1` | `cis` | CIS Red Hat Enterprise Linux 9 v2.0.0 |
| Ubuntu 24.04 | `ubuntu2404` | `cis_level1_server` | `cis_level2_server` | CIS Ubuntu Linux 24.04 LTS v1.0.0 |

These are the benchmark versions the lockdown roles apply. The table lives in [`versions.yml`](../versions.yml) (`score.products`), beside the pinned SSG release.

The score is raw: rules passed, divided by rules passed plus rules failed. A rule the image does not meet on purpose, with an entry in the exception registry, still counts as failed, so the number is what an outside scanner would report. Rules that are not applicable, have no automated check, or are only informational are left out of the score and reported as skipped; a rule OpenSCAP could not evaluate is reported as an error and left out too.

Each profile is a suite in the report. Its first check is the score, with the rules passed and failed as metrics; the rest are the rules, under their CIS section, at SSG's severity, with the CIS control numbers in their detail. The report fails only on the Level 1 score: it counts critical results alone, and only the Level 1 score check is critical, so a failed rule shows as a warning. Level 2 Server is scored and reported, not gated, since the golden images apply Level 1.

OpenSCAP's own HTML report for each profile is kept beside the results (`score/cis_level1_server-report.html`), with its results file, for anyone who wants SSG's view of a rule.

## Changing the bar

The bar is `verify_score_min_percent` in [`ansible/verify/vars.yml`](../ansible/verify/vars.yml), 85 by default. An image can set its own in `image.yml`, and a role image takes its base's unless it sets one:

```yaml
score:
  min_percent: 90
```

Lower an image's bar only with the reason recorded, as with any exception: a score that drops is the prompt to look at what changed.

## The pin

SSG is pinned in `versions.yml` to a release and the SHA-256 of its archive. `just test` and the Azure smoke test download it once into `.cache/ssg/`, with retries, check the hash, and unpack only the datastreams in the table. Renovate bumps the release after it is 7 days old, and `just repin` (`just pin-tools`) takes the new archive's SHA-256 only once it matches the release's own SHA-512 file and the digest GitHub recorded when it was uploaded.

## Where the results are published

After every run of an image's pipeline on `main` that gets as far as the score, a job of its own (`just publish`, [`scripts/publish.sh`](../scripts/publish.sh)) commits the results to the [`results`](https://github.com/libre-devops/packer-images/tree/results) branch, which shares no history with `main`:

| File | What it is |
|---|---|
| `README.md` | An index: each image and target's scores, the audit gate's verdict, the tools' tests, when they were measured and the commit |
| `<image>/<target>/README.md` | The image's page: the same, with the run that measured them |
| `<image>/<target>/score.md`, `audit.md`, `tests.md` | The reports' Markdown: the score, the gate's summary with the audit report, and the tools' tests for a role image |
| `<image>/<target>/level1.json`, `level2.json` | A [shields.io endpoint](https://shields.io/badges/endpoint-badge) badge for each score, which the README's badges read: Level 1 green at or over its bar and red under it, Level 2 blue, as it is only reported |
| `<image>/<target>/results.json` | The same as data, from which the index is built |

The badges change when the results do, without a commit to `main`, so the README never carries a run's results as text that goes stale. The run's artifact keeps the HTML pages, JSON and JUnit for 90 days. A pull request's results are not published, as they would replace `main`'s with a change not yet merged, and the build job never holds a token that can write: only the publish job can, and only to commit through GitHub's API, which signs the commit. Every image publishes to the one branch, so a publish that finds the branch moved since it read it reads it again and retries.

To see what a publish would commit without writing anything, run `DRY_RUN=1 GITHUB_REPOSITORY=<owner>/<repo> just publish <image>` after a test; it puts the branch as it would be in `output/<image>/<target>/published/`. An adopter's own pipeline publishes to its own repository's `results` branch, or another set by `RESULTS_BRANCH`, and the badge addresses in the README name the repository.

## Planned

Once images are published, the score goes beside each version too, in the gallery and its release notes, and a score that drops against the image's last release fails the build, through the report role's comparison with an earlier run.
