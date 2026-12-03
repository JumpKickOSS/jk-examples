#!/usr/bin/env bash
# publish-dry-run.sh: `jk publish -S -U` as a release makes it, from this directory's committed files.
# jk publishes only a release: inside git, a clean checkout at the version's tag (v0.1.0); any other
# tree builds -SNAPSHOT names and `jk publish` refuses before building, a dry run included. This
# repository is never at a scenario's tag, so the dry run runs on a copy outside git, where a
# publish is a release (plain names). Run from the scenario directory.
set -euo pipefail
scratch="$(mktemp -d)"
trap 'rm -rf "$scratch"' EXIT
git ls-files -z . | tar --null -T - -cf - | tar -xf - -C "$scratch"
cd "$scratch"
jk publish -S -U "$@"
ls target/sbom
