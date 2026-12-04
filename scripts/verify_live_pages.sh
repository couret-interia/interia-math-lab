#!/usr/bin/env bash
set -euo pipefail

site=${1%/}
if [[ "$site" != https://* ]]; then
    echo "Expected the HTTPS GitHub Pages deployment URL." >&2
    exit 2
fi

download=$(mktemp)
trap 'rm -f "$download"' EXIT

verify_file() {
    local source=$1
    local route=$2
    local checksum
    checksum=$(sha256sum "$source")
    checksum=${checksum%% *}
    local url="$site/$route?checksum=$checksum"

    for attempt in 1 2 3 4 5 6; do
        if curl --fail --silent --show-error --location \
            --proto '=https' --proto-redir '=https' --max-time 10 \
            --output "$download" "$url" && cmp -s "$source" "$download"; then
            echo "Verified $source"
            return
        fi
        if [[ "$attempt" != 6 ]]; then
            sleep 5
        fi
    done

    echo "The deployed file did not match $source." >&2
    return 1
}

verify_file 'pages/trois-residus/index.html' 'trois-residus/'
verify_file 'pages/trois-residus/decomptes.csv' 'trois-residus/decomptes.csv'
verify_file 'pages/trois-residus/fibres/fibres-3-96.csv' 'trois-residus/fibres/fibres-3-96.csv'
