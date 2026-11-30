#!/usr/bin/env bash
# Publishes an image's test results. The report of the tools' own tests comes from
# ansible-role-test-results-report, which in GitHub Actions puts its Markdown in the job's summary
# itself; its HTML page, JSON and JUnit go in the workflow's artifact. This adds the CIS audit
# gate's summary beside it, so every run's page shows both, and prints both for a local run.
#
# Usage: scripts/report.sh <image> [target]
#
# Reads output/<image>/<target>/audit/summary.md and output/<image>/<target>/tests/test-results.md,
# whichever exist, after `just test` or `just azure-smoke`.

set -euo pipefail

image=${1:?usage: report.sh <image> [target]}
target=${2:-qemu}

repo=$(cd -- "$(dirname -- "$0")/.." && pwd)
out="$repo/output/$image/$target"
audit="$out/audit/summary.md"
tests="$out/tests/test-results.md"

if [[ -n ${GITHUB_STEP_SUMMARY:-} ]]; then
	if [[ -s $audit ]]; then
		cat -- "$audit" >>"$GITHUB_STEP_SUMMARY"
	else
		printf '## Audit: %s (%s)\n\nNo audit summary: the run stopped before the audit.\n' "$image" "$target" >>"$GITHUB_STEP_SUMMARY"
	fi
fi

found=0
for file in "$audit" "$tests"; do
	[[ -s $file ]] || continue
	cat -- "$file"
	printf '\n'
	found=1
done
if ((found == 0)); then
	printf '## Results: %s (%s)\n\nNo audit summary or test report: the run stopped before the test.\n' "$image" "$target"
fi
if [[ -s $out/tests/test-results.html ]]; then
	printf 'The tools'"'"' test report, to open in a browser: %s\n' "$out/tests/test-results.html"
fi
