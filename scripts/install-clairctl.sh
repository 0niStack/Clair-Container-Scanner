#!/usr/bin/env bash
set -euo pipefail
VERSION="${1:-4.9.0}"
case "$(uname -m)" in
  x86_64) ARCH=amd64 ;;
  aarch64|arm64) ARCH=arm64 ;;
  *) echo "Unsupported architecture: $(uname -m)" >&2; exit 1 ;;
esac
mkdir -p bin
curl -fL -o bin/clairctl \
  "https://github.com/quay/clair/releases/download/v${VERSION}/clairctl-linux-${ARCH}"
chmod +x bin/clairctl
echo "Installed bin/clairctl v${VERSION}"
