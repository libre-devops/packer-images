#!/usr/bin/env bash
# For an image's workflow on main: publishes the image's latest test results to the results branch,
# which the README's CIS score badges read. It commits the image's page (the scores, the audit
# gate's verdict and the tools' tests), the three reports' Markdown, a shields.io badge for each
# score, and the branch's index, rebuilt from every image's results.json so each run keeps the
# others' rows. The HTML pages, JSON and JUnit stay in the run's artifact.
#
# Every image's workflow publishes to the one branch, so two can race. The commit goes through
# GitHub's createCommitOnBranch API, as push-pins.sh's does, so GitHub signs it, and it applies
# only if the branch has not moved since it was read: a publish that loses the race reads the
# branch again and retries, as it does after a network failure. The first publish starts the
# branch, with no history shared with main.
#
# Usage: scripts/publish.sh <image> [target]   (needs GH_TOKEN and GITHUB_REPOSITORY)
#
# RESULTS_BRANCH names another branch. DRY_RUN=1 reads the branch, builds what it would commit
# into output/<image>/<target>/published/ and stops there, writing nothing to GitHub.

set -euo pipefail

image=${1:?usage: publish.sh <image> [target]}
target=${2:-qemu}
: "${GITHUB_REPOSITORY:?publish.sh: GITHUB_REPOSITORY is not set}"
branch=${RESULTS_BRANCH:-results}
repo=$(cd -- "$(dirname -- "$0")/.." && pwd)
cd -- "$repo"
export PATH="$repo/.tools/bin:$repo/.venv/bin:$PATH"
images=(uv run --quiet --project "$repo" "$repo/scripts/images.py")
site="${GITHUB_SERVER_URL:-https://github.com}/$GITHUB_REPOSITORY"
api="repos/$GITHUB_REPOSITORY"
folder="$image/$target"
attempts=5

work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT

"${images[@]}" results-page "$image" "$target" --output "$work/new" --repository "$site"
if [[ ! -s $work/new/$folder/results.json ]]; then
	echo "publish.sh: nothing to publish for $folder: the run stopped before the CIS score" >&2
	exit 0
fi

# The branch's head commit, or nothing when the branch does not exist yet.
branch_head() {
	local out
	if out=$(gh api "$api/git/ref/heads/$branch" --jq .object.sha 2>&1); then
		echo "$out"
	elif [[ $out == *"HTTP 404"* ]]; then
		echo ""
	else
		echo "$out" >&2
		return 1
	fi
}

# The branch starts with only its index, and no parent commit.
start_branch() {
	mkdir -p -- "$work/start"
	"${images[@]}" results-index "$work/start" --repository "$site"
	tree=$(jq -n --rawfile content "$work/start/README.md" \
		'{tree: [{path: "README.md", mode: "100644", type: "blob", content: $content}]}' |
		gh api "$api/git/trees" --input - --jq .sha)
	commit=$(jq -n --arg tree "$tree" '{message: "Start the results branch", tree: $tree, parents: []}' |
		gh api "$api/git/commits" --input - --jq .sha)
	gh api "$api/git/refs" -f ref="refs/heads/$branch" -f sha="$commit" >/dev/null
	echo "publish.sh: started the $branch branch" >&2
}

# One try: read the branch, rebuild the index with this image's new record, and commit both on top
# of the head that was read. Runs in a subshell with errexit, so any failure ends the try.
publish_once() {
	head=$(branch_head)
	if [[ -z $head ]]; then
		if [[ -n ${DRY_RUN:-} ]]; then
			echo "publish.sh: DRY_RUN: $branch does not exist yet, so the first publish would start it" >&2
		else
			start_branch
			head=$(branch_head)
		fi
	fi

	branch_view="$work/branch"
	rm -rf -- "$branch_view"
	mkdir -p -- "$branch_view"
	: >"$work/paths"
	if [[ -n $head ]]; then
		gh api "$api/git/trees/$head?recursive=1" --jq '.tree[] | select(.type == "blob") | .path' >"$work/paths"
	fi
	# The other images' records, for the index.
	while IFS= read -r path; do
		if [[ $path =~ ^[^/]+/[^/]+/results\.json$ && $path != "$folder/results.json" ]]; then
			mkdir -p -- "$branch_view/${path%/*}"
			gh api -H "Accept: application/vnd.github.raw+json" "$api/contents/$path?ref=$head" >"$branch_view/$path"
		fi
	done <"$work/paths"
	mkdir -p -- "$branch_view/$folder"
	cp -- "$work/new/$folder/"* "$branch_view/$folder/"
	"${images[@]}" results-index "$branch_view" --repository "$site"

	# The index and this image's files, and any file this image published before that it no
	# longer has (tests.md, if its tests stopped running).
	(cd -- "$branch_view" && printf '%s\n' README.md "$folder"/*) >"$work/changed"
	awk -v prefix="$folder/" 'index($0, prefix) == 1' "$work/paths" | { grep -vxF -f "$work/changed" || true; } >"$work/removed"

	if [[ -n ${DRY_RUN:-} ]]; then
		published="$repo/output/$folder/published"
		rm -rf -- "$published"
		cp -r -- "$branch_view" "$published"
		echo "publish.sh: DRY_RUN: would commit to $branch at ${head:-its start}:" >&2
		sed 's/^/  /' "$work/changed" >&2
		sed 's/^/  remove /' "$work/removed" >&2
		echo "publish.sh: DRY_RUN: the branch as it would be is in $published" >&2
		return 0
	fi

	jq -n '[]' >"$work/additions.json"
	while IFS= read -r path; do
		base64 -w0 -- "$branch_view/$path" >"$work/content"
		jq --arg path "$path" --rawfile contents "$work/content" '. + [{path: $path, contents: $contents}]' \
			"$work/additions.json" >"$work/next.json"
		mv -- "$work/next.json" "$work/additions.json"
	done <"$work/changed"
	jq -R '{path: .}' "$work/removed" | jq -s . >"$work/deletions.json"

	jq -n \
		--arg repository "$GITHUB_REPOSITORY" \
		--arg branch "$branch" \
		--arg head "$head" \
		--arg headline "Publish the results of $image ($target)" \
		--arg body "$(jq -r '"Tested at \(.commit // "an unknown commit")" + (if .run then " in \(.run)" else "" end) + "."' \
			"$work/new/$folder/results.json")" \
		--slurpfile additions "$work/additions.json" \
		--slurpfile deletions "$work/deletions.json" \
		'{
			query: "mutation($input: CreateCommitOnBranchInput!) { createCommitOnBranch(input: $input) { commit { oid url } } }",
			variables: {input: {
				branch: {repositoryNameWithOwner: $repository, branchName: $branch},
				expectedHeadOid: $head,
				message: {headline: $headline, body: $body},
				fileChanges: {additions: $additions[0], deletions: $deletions[0]}
			}}
		}' >"$work/request.json"
	url=$(gh api graphql --input "$work/request.json" --jq .data.createCommitOnBranch.commit.url)
	echo "publish.sh: committed $url" >&2
	echo "publish.sh: $image ($target) is at $site/tree/$branch/$folder" >&2
}

for attempt in $(seq 1 "$attempts"); do
	set +e
	(
		set -e
		publish_once
	)
	status=$?
	set -e
	if ((status == 0)); then
		exit 0
	fi
	if ((attempt < attempts)); then
		delay=$((10 * attempt + RANDOM % 10))
		echo "publish.sh: the try failed, perhaps as another image's publish moved $branch first; trying again in ${delay}s ($attempt/$attempts)" >&2
		sleep "$delay"
	fi
done
echo "publish.sh: could not publish $folder to $branch after $attempts tries" >&2
exit 1
