#!/usr/bin/env bash
# Download WHO Global Health Observatory reported measles (WHS3_62) and rubella (WHS3_57) cases and the country list.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p archive
UA="datahub-research (contact: https://datahub.io)"
for c in WHS3_62 WHS3_57; do
  curl -sSf --retry 3 -A "$UA" -o "archive/$c.json" "https://ghoapi.azureedge.net/api/$c"
done
curl -sSf --retry 3 -A "$UA" -o archive/countries.json "https://ghoapi.azureedge.net/api/DIMENSION/COUNTRY/DimensionValues"
