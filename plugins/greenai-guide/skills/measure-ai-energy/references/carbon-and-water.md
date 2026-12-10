# Carbon, water and embodied emissions

Contents

- Energy to carbon
- Location-based versus market-based
- Grid carbon intensity data
- The SCI score
- PUE and WUE
- Water footprint
- Embodied carbon

## Energy to carbon

Carbon is energy multiplied by the carbon intensity of the grid where and when the work ran, plus embodied
emissions if they are in the boundary. Keep energy as the primary figure: carbon changes with the grid, energy
changes with the work.

- Use the grid where the computing happened: for cloud and hosted AI, the data centre's region, not the user's
  office.
- Match intensity to the hours the energy was used. Fall back to annual national averages only when nothing finer
  exists, and say so.
- Record the data source and its time resolution with every figure; two honest figures can differ just because of
  the grid data.
- A carbon fall that comes only from a cleaner grid is not an efficiency gain. Report it as what it is.

## Location-based versus market-based

- **Location-based** uses the physical grid's intensity. Software carbon calculations, including SCI, use this.
  Certificates and green tariffs do not change the physical grid at a given hour.
- **Market-based** reflects contracts, certificates and PPAs. The GHG Protocol's Scope 2 guidance asks for both a
  location-based and a market-based figure for purchased electricity
  ([greenai.guide](https://greenai.guide/how-do-i/report-ai-emissions-in-a-sustainability-report/)).
- Never report only market-based figures: they can make AI look carbon-free. Offsets are reported separately and
  never netted off silently.

## Grid carbon intensity data

| Source | Coverage | Offers |
|---|---|---|
| Carbon Intensity API (National Energy System Operator) | Great Britain, 14 regions | Estimates and forecasts more than 96 hours ahead ([greenai.guide](https://greenai.guide/how-do-i/find-grid-carbon-intensity-data/)) |
| Electricity Maps | More than 350 zones worldwide | Real-time, forecast and historical data ([greenai.guide](https://greenai.guide/how-do-i/find-grid-carbon-intensity-data/)) |
| Google Cloud region data | Google Cloud regions | Grid carbon intensity and carbon-free energy share per region |
| Cloud providers' carbon dashboards | Your account | Monthly estimates |

The Green Software Foundation's guidance on the I term prefers the most frequent, region-specific data available.

## The SCI score

The Software Carbon Intensity specification, published as ISO/IEC 21031:2024, defines
SCI = ((E × I) + M) per R ([greenai.guide](https://greenai.guide/how-do-i/calculate-an-sci-score-for-an-ai-feature/)).

| Term | Meaning | Where to get it for AI |
|---|---|---|
| E | Energy used, in kWh | Meter your own servers or GPUs; estimate hosted APIs from tokens |
| I | Location-based grid intensity, gCO₂e/kWh | Regional, ideally hourly, grid data |
| M | Embodied emissions allocated to the period | Hardware or cloud supplier data, shared by use time |
| R | Functional unit | Per request, answer, document or successful task |

Procedure: choose R, write down the boundary, measure or estimate E over a period, multiply by I for where and
when it ran, add M for the same period, divide by the units delivered in that period. Recalculate after every
change.

Rules: certificates, PPAs and offsets do not reduce the score; it falls only when the software uses less energy,
runs on cleaner electricity at the time, or uses less hardware. If M is left out, say so in the boundary. Never
compare scores with different boundaries or units. SCI is a rate, so report the total beside it.

## PUE and WUE

- **PUE** (power usage effectiveness) is total facility energy divided by IT equipment energy; 1.0 would mean
  every kilowatt-hour reaches the computers. The Uptime Institute's 2026 global survey put the average at 1.52
  ([greenai.guide](https://greenai.guide/how-do-i/understand-pue-and-wue/)).
- **WUE** (water usage effectiveness) is on-site water in litres divided by IT energy in kilowatt-hours; it usually
  excludes water used by the power stations.
- Read them together: evaporative cooling uses water but can save electricity; air or closed-loop cooling can do
  the reverse. The right balance depends on local water stress and the grid.
- Check whether a figure is for one site or a fleet average, and the period (ideally a full year).
- Low PUE is not green on its own: a site on a high-carbon grid can still have a large footprint, and PUE says
  nothing about oversized models or idle GPUs inside.
- In the EU, operators of data centres with at least 500 kW of IT power demand must report energy and water use
  under Delegated Regulation 2024/1364 ([greenai.guide](https://greenai.guide/how-do-i/understand-pue-and-wue/)).

To apply PUE in an estimate, multiply IT energy by the site's PUE only if the overhead is in your boundary and not
already included in the source figure.

## Water footprint

Estimate water from energy, then say where it was used:

- On-site: energy multiplied by the site's WUE.
- Off-site: water used per kilowatt-hour by the local power stations, if in the boundary.
- Manufacturing: chip making uses water too, for wide boundaries.

Published per-prompt figures differ mostly because they count different things: Google reports 0.26 mL for a
median Gemini text prompt, while Mistral AI's life-cycle assessment, counting more stages, gives 45 mL for a
400-token response ([greenai.guide](https://greenai.guide/how-do-i/estimate-the-water-footprint-of-ai/)). Do not
compare them directly.

Separate withdrawal (taken and returned) from consumption (evaporated), name the location and note water stress,
and give a range.

## Embodied carbon

Embodied carbon is the emissions from making, shipping and disposing of hardware. Its share grows as grids get
cleaner: Wu and colleagues at Meta reported in 2022 that it was roughly 30% of the footprint of Meta's large-scale
machine learning ([greenai.guide](https://greenai.guide/how-do-i/account-for-embodied-carbon-of-ai-hardware/)).

Allocate it as the SCI M term:

- Take the device's total embodied emissions from the manufacturer or supplier.
- Divide by expected lifetime to get emissions per year or per hour.
- Multiply by the time your work reserved it and the share of the machine used.

For cloud, ask whether the provider's carbon reporting includes manufacturing (Scope 3) and how it is allocated
([greenai.guide](https://greenai.guide/how-do-i/account-for-embodied-carbon-of-ai-hardware/)). State the assumed
lifetime; replacing kit early raises the yearly share, and buying new hardware for a small efficiency gain can
cost more than it saves.
