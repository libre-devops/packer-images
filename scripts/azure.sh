#!/usr/bin/env bash
# The Azure target's stages (docs/azure.md), each behind a just recipe. The work is
# ansible/azure-run.yml's, which says what each stage does; this script only gives it the pinned
# tools and, for a smoke test, the image's rendered settings, and destroys the smoke test's VM
# whether the test passes or fails, which a play after a failed one cannot.
#
#   scripts/azure.sh gallery          make the run's resource group, gallery and image definitions
#   scripts/azure.sh smoke <image>    boot a VM from the image's version, check it, audit it, gate
#                                     it, then destroy it (KEEP=1 leaves it running)
#   scripts/azure.sh destroy          delete everything the run made
#
# Anything after the stage (and the image) goes to ansible-playbook, such as -v.

set -euo pipefail

stage=${1:?usage: azure.sh gallery|smoke <image>|destroy}
repo=$(cd -- "$(dirname -- "$0")/.." && pwd)
# The pinned Packer (`just tools`) and the locked Python tools (`just deps`).
export PATH="$repo/.tools/bin:$repo/.venv/bin:$PATH"
export ANSIBLE_CONFIG="$repo/ansible.cfg"
images=(uv run --quiet --no-sync "$repo/scripts/images.py")

run() {
	ansible-playbook -i "$repo/ansible/inventory/controller.yml" "$repo/ansible/azure-run.yml" -e azure_stage="$1" "${@:2}"
}

case $stage in
gallery | destroy)
	run "$stage" "${@:2}"
	;;

smoke)
	image=${2:?usage: azure.sh smoke <image>}
	target=azure-arm
	out="$repo/output/$image/$target"
	workdir=$(mktemp -d)
	# The same settings the QEMU test gives verify.yml (scripts/test.sh).
	"${images[@]}" render "$image" "$target" --workdir "$workdir"
	status=0
	run smoke -e azure_image="$image" -e azure_workdir="$workdir" \
		-e "@$workdir/hardening.yml" \
		-e "@$workdir/tools.yml" \
		-e image_target="$target" \
		-e image_name="$image" \
		-e image_commit="$(git -C "$repo" describe --always --dirty --abbrev=12 2>/dev/null || echo unknown)" \
		-e image_run_url="${GITHUB_RUN_ID:+$GITHUB_SERVER_URL/$GITHUB_REPOSITORY/actions/runs/$GITHUB_RUN_ID}" \
		-e verify_audit_archive="$("${images[@]}" audit-archive "$image")" \
		-e verify_audit_binary="$("${images[@]}" audit-binary "$image")" \
		-e verify_audit_output="$out/audit/" \
		-e verify_tests_output="$out/tests/" \
		-e verify_score_content="$("${images[@]}" score-content)" \
		-e verify_score_output="$out/score/" "${@:3}" || status=$?
	if [[ ${KEEP:-0} == 1 ]]; then
		echo "KEEP=1: the VM is still running, with its key in $workdir. Remove it with: just azure-destroy" >&2
		exit "$status"
	fi
	down=0
	run smoke-down -e azure_image="$image" "${@:3}" || down=$?
	rm -rf -- "$workdir"
	if ((status == 0)); then
		status=$down
	fi
	exit "$status"
	;;

*)
	echo "usage: azure.sh gallery|smoke <image>|destroy" >&2
	exit 2
	;;
esac
