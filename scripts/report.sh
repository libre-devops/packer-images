#!/usr/bin/env bash
# Publishes an image's test results. Three reports come from ansible-role-test-results-report: the
# CIS audit (audit/report/), the independent CIS score (score/report/) and the tools' own tests
# (tests/). In GitHub Actions it puts each one's Markdown in the job's summary itself; their HTML
# pages, JSON and JUnit go in the workflow's artifact. This adds the CIS audit gate's summary beside
# them, so every run's page shows it too, and for a local run prints the gate's summary, the score
# and the tools' tests, and where each HTML page is.
#
# Usage: scripts/report.sh <image> [target]
#
# Reads output/<image>/<target>/, whichever reports exist, after `just test` or `just azure-smoke`.

set -euo pipefail

image=${1:?usage: report.sh <image> [target]}
target=${2:-qemu}

repo=$(cd -- "$(dirname -- "$0")/.." && pwd)
out="$repo/output/$image/$target"
audit="$out/audit/summary.md"
score="$out/score/report/test-results.md"
tests="$out/tests/test-results.md"

if [[ -n ${GITHUB_STEP_SUMMARY:-} ]]; then
	if [[ -s $audit ]]; then
		cat -- "$audit" >>"$GITHUB_STEP_SUMMARY"
	else
		printf '## Audit: %s (%s)\n\nNo audit summary: the run stopped before the audit.\n' "$image" "$target" >>"$GITHUB_STEP_SUMMARY"
	fi
fi

found=0
for file in "$audit" "$score" "$tests"; do
	[[ -s $file ]] || continue
	cat -- "$file"
	printf '\n'
	found=1
done
if ((found == 0)); then
	printf '## Results: %s (%s)\n\nNo audit summary or report: the run stopped before the test.\n' "$image" "$target"
fi
for page in "CIS audit:$out/audit/report/test-results.html" "CIS score:$out/score/report/test-results.html" \
	"Tools' tests:$out/tests/test-results.html"; do
	if [[ -s ${page#*:} ]]; then
		printf '%s, to open in a browser: %s\n' "${page%%:*}" "${page#*:}"
	fi
done
