#!/bin/bash
# Usage (from reactor/): release.sh -p pkg:version [-p ...] -v release-version
set -e

PACKAGES=()
while getopts "p:v:" opt; do
  case "$opt" in
    p) PACKAGES+=("$OPTARG") ;;
    v) VERSION="$OPTARG" ;;
    *) exit 1 ;;
  esac
done
[ ${#PACKAGES[@]} -gt 0 ] && [ -n "$VERSION" ] || { echo "Need -p and -v"; exit 1; }

# Build in a temporary folder, so reactor/packages is never touched.
reactor=$PWD
work=$(mktemp -d)
cp pkgrepo-build.yml "$work/"
for entry in "${PACKAGES[@]}"; do
  pkg=${entry%%:*}; ver=${entry#*:}
  mkdir -p "$work/packages/$pkg"
  cp -r "packages/$pkg/$ver" "$work/packages/$pkg/$ver"
done

(cd "$work" && kctrl package repo release -v "$VERSION" -y)

out="$reactor/releases/$VERSION"
mkdir -p "$out"
cp "$work/package-repository.yml" "$out/"
{
  echo "packages:"
  for entry in "${PACKAGES[@]}"; do
    echo "  - refName: ${entry%%:*}"
    echo "    version: ${entry#*:}"
  done
} > "$out/packages.yml"
