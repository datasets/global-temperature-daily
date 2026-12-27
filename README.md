By mid-December 2026, 145 days had been hotter than any day before 2023. This dataset gives the global average near-surface air temperature for every day since 1 January 1940, with the 1991-2020 average for that day and the difference from it, from the Copernicus Climate Change Service's ERA5 reanalysis, plus annual averages. It is updated weekly.

## What stands out

- **The hottest day on record was 22 July 2024.** The global average reached 17.16°C, just above the day after (17.15°C). The record before 2023 was 16.80°C, on 13 August 2016.
- **Late November 2026 was further above normal than any day before.** On 28 November 2026 the world was 1.39°C warmer than the 1991-2020 average for the date, beating the record of 1.16°C set on 17 November 2023.
- **The last decade was about 1.1°C warmer than the 1940s.** 2016-2025 averaged 0.44°C above the 1991-2020 average, against 0.66°C below it in the 1940s.
- **2024 was the warmest complete year to 2025**, at 0.72°C above the 1991-2020 average, ahead of 2023 and 2025 (0.60°C and 0.59°C). 2026 was running close to it, at 0.70°C, up to mid-December.

## Data

- `data/daily.csv`: one row per day from 1 January 1940: the global mean temperature, the 1991-2020 average for that day and the difference.
- `data/annual.csv`: the yearly mean temperature and mean difference from the 1991-2020 average.

Temperatures are in degrees Celsius. The latest few days are preliminary.

## Method and caveats

ERA5 is a reanalysis: a weather model run over the past and constrained by billions of observations, giving a complete hourly picture of the globe since 1940. The daily value is the average of the hourly global means from 00 to 23 UTC. Because there were far fewer observations before the 1950s, especially over the oceans and the southern hemisphere, the early decades are less certain. The global temperature swings by about 4°C through the year (the northern hemisphere's summer is the warmest time for the globe), so compare days with the same date, using the difference from the 1991-2020 average, rather than days in different seasons. The annual temperature for an incomplete year is not comparable with full years; use its anomaly. These figures are relative to 1991-2020. For annual averages, Copernicus adds 0.88°C to get the difference from pre-industrial times (1850-1900); for single days the offset varies between about 0.8 and 1.0°C. Until the last, cooler weeks of December are in, for example, an unfinished 2026 shows a higher annual temperature than 2024.

## Source and licence

Copernicus Climate Change Service (C3S) / ECMWF, [Climate Pulse](https://pulse.climate.copernicus.eu/), daily ERA5 global 2-metre temperature series, retrieved 19 December 2026 and archived in `archive/`. ERA5 is released under the [Copernicus CC-BY licence](https://cds.climate.copernicus.eu/licences/cc-by). Credit: Generated using Copernicus Climate Change Service information 2026 (C3S/ECMWF, CC BY 4.0). Neither the European Commission nor ECMWF is responsible for any use of this information.

## Upkeep

Living, updated weekly. Climate Pulse updates the series daily; a GitHub Action (`.github/workflows/update.yml`) re-downloads it every Monday (`scripts/fetch.sh`), rebuilds the CSVs (`scripts/build.py`) and commits them when they change, after a data check.
