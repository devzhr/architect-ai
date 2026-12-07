#!/usr/bin/env bash
# Build dist/architect-ai.skill (a zip with the skill folder at its root) for claude.ai upload.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p dist && rm -f dist/architect-ai.skill
(cd skills && zip -qr ../dist/architect-ai.skill architect-ai -x '*.DS_Store')
echo "dist/architect-ai.skill"
