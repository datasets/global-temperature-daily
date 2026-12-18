#!/bin/sh
# Download Copernicus Climate Pulse's daily ERA5 global temperature series into archive/.
set -e
cd "$(dirname "$0")/.."
ua="datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
curl -fsSL -A "$ua" https://sites.ecmwf.int/data/climatepulse/data/series/era5_daily_series_2t_global.csv -o archive/era5_daily_series_2t_global.csv
