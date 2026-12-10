# Supplier questions, requirements and KPIs

All criteria come from the greenai.guide [AI procurement criteria builder](https://greenai.guide/tools/ai-procurement/).
Wording is the builder's, sometimes shortened. Replace "[unit]" with the buyer's functional unit. Do not strengthen
the wording or add obligations.

## Contents

- How to read this file
- Minimum requirements (pass/fail)
- Scored questions
- Detailed reporting KPIs
- Quick selection by buying type

## How to read this file

Each entry gives its builder id, level (starter, standard, leading; higher levels include lower ones) and the buying
types it applies to: `api`, `saas`, `custom`, `hosting`, `hardware`, or `all`. Scored questions also give the
suggested weight and, where the builder has one, an optional pass/fail minimum. The full marking guide for each question
is on the [builder page](https://greenai.guide/tools/ai-procurement/); the common scale is in
[evaluating-answers.md](evaluating-answers.md).

## Minimum requirements (pass/fail)

**Commitment and self-declaration** (`req-commitment`; starter; all)
Name the person responsible for the environmental information in your bid. Confirm that the information is accurate
to the best of your knowledge, that you say which figures are measured and which are estimated, and that you will tell
us if any of it changes during the contract.
Pass: a named person and the confirmation are given.

**Honest environmental claims** (`req-claims`; starter; all)
Confirm that any environmental claim you make about the offered service or product, such as "green", "sustainable" or
"carbon neutral", can be backed by evidence you will share with us on request, and that you say clearly when a claim
depends on offsets or renewable energy certificates.
Pass: confirmation given.

**Where the work will run** (`req-regions`; standard; api, saas, custom, hosting)
List the countries and cloud regions or data centres where our data will be stored and where the AI processing
(including model inference by any subcontractor or model provider) will take place.
Pass: locations listed for both storage and AI processing. Rarely sensitive, since it is also needed for data protection.

**EU data-centre reporting** (`req-eu-data-centres`; standard; api, saas, hosting)
If any data centre used is in the EU and has an installed IT power demand of at least 500 kW, confirm that its operator
reports under the EU data-centre reporting scheme (Article 12 of the Energy Efficiency Directive (EU) 2023/1791 and
Delegated Regulation (EU) 2024/1364), and give the latest reported PUE, WUE and renewable energy figures for those
sites. If none is covered, say so. See the [builder](https://greenai.guide/tools/ai-procurement/).
Pass: figures for covered sites, or a clear statement that none is covered.

**Energy information for general-purpose AI models** (`req-gpai-energy`; standard; api, saas, custom)
Name the AI models the service uses and who provides them. For any general-purpose AI model placed on the EU market,
state whether you can share the model's known or estimated energy consumption, which its provider must document under
the EU AI Act (Article 53 and Annex XI). That documentation goes to regulators on request, not to customers, so buyers
need to ask ([builder](https://greenai.guide/tools/ai-procurement/)).
Pass: models and providers named, and a clear answer on the energy figure.

**Organisation carbon reduction plan** (`req-carbon-plan`; standard; all)
Provide your current carbon reduction plan or climate transition plan, with your Scope 1 and Scope 2 emissions, the
Scope 3 emissions you report, and your reduction targets. In the UK, PPN 006 already requires a Carbon Reduction Plan
for central government contracts above £5 million a year (including VAT), so many suppliers have one
([builder](https://greenai.guide/tools/ai-procurement/)).
Pass: a plan with current Scope 1 and 2 emissions and dated targets.

**Ecodesign rules for servers and storage** (`req-ecodesign`; standard; hardware)
Confirm that the servers and data storage products offered meet the ecodesign requirements of Regulation (EU) 2019/424
where it applies, and provide the product information it requires for each model offered
([builder](https://greenai.guide/tools/ai-procurement/)).
Pass: confirmation and product information, or a clear reason the regulation does not apply.

**Environmental management system** (`req-ems`; leading; all)
Provide evidence of an environmental management system that covers the services offered: ISO 14001 certification or
an equivalent system, with its scope. Accept equivalent systems ([builder](https://greenai.guide/tools/ai-procurement/)).
Pass: a current certificate or equivalent covering the services offered.

## Scored questions

Weights and minimums below are the builder's suggestions ([builder](https://greenai.guide/tools/ai-procurement/)).

**Is this kind of AI needed?** (`q-necessity`; starter; api, saas, custom; weight 2, [builder](https://greenai.guide/tools/ai-procurement/))
For each AI feature in your offer, explain why that kind of AI is needed for our requirement, and which simpler options
(for example rules, search, or a smaller non-generative model) you considered and why you did or did not choose them.
Good: feature-by-feature reasons, simpler options named and honestly compared.

**Right-sized models and routing** (`q-right-sizing`; starter; api, saas, custom; weight 3, [builder](https://greenai.guide/tools/ai-procurement/))
Which model sizes or versions will be used for our work? Explain how you match the model to the task, for example by
using smaller or task-specific models, or by routing simple requests to smaller models, and whether we can choose a
smaller model where it meets our quality needs.
Good: named models per task, a routing approach, and the buyer's choice. Minimum: at least one smaller or more
efficient model option is available.

**How you measure, report and improve** (`q-measure-approach`; starter; all; weight 3, [builder](https://greenai.guide/tools/ai-procurement/))
Describe how you measure or estimate the energy use and greenhouse gas emissions of the service: what you measure, how
often, which method or standard you follow, which figures are measured and which estimated, and how you use the
results to improve.
Good: what is measured, frequency, a named method (such as the Software Carbon Intensity specification), the boundary,
and an example of a change made because of the results. This is the core question: you are checking whether the
supplier has a real, repeatable way of knowing its footprint, not judging the numbers.

**Energy and emissions per unit of service** (`q-energy-per-unit`; standard; api, saas, custom, hosting; weight 3, [builder](https://greenai.guide/tools/ai-procurement/))
Give the energy use (in watt-hours) and greenhouse gas emissions (in grams of CO2 equivalent) per [unit], say whether
each figure is measured or estimated, and state the boundary: for example accelerators only, whole servers, idle
capacity, data-centre overhead (PUE) and networking. If you cannot give a figure yet, explain when and how you will.
Minimum: a figure per unit, or a dated commitment to provide one, with the method and boundary stated.

**Location-based and market-based carbon** (`q-location-market`; standard; api, saas, custom, hosting; weight 2, [builder](https://greenai.guide/tools/ai-procurement/))
Give the emissions of the service on both a location-based basis (average carbon intensity of the grids where the
electricity is used) and a market-based basis (reflecting your energy contracts and certificates). Describe the
contracts and certificates behind the market-based figure, such as power purchase agreements or guarantees of origin,
and whether they are matched hour by hour.
Minimum: a location-based emissions figure is given.

**Data-centre efficiency and energy sources** (`q-hosting-efficiency`; standard; api, saas, custom, hosting; weight 2, [builder](https://greenai.guide/tools/ai-procurement/))
For each data centre that will run our work, give the PUE and the share of renewable energy for the last full year,
say how they were measured (for example to ISO/IEC 30134-2 or EN 50600-4-2 for PUE), and describe the evidence for the
renewable share ([builder](https://greenai.guide/tools/ai-procurement/)).
Minimum: a PUE figure with its measurement period for each site.

**Water use** (`q-water`; standard; api, saas, custom, hosting; weight 2, [builder](https://greenai.guide/tools/ai-procurement/))
For each data centre that will run our work, give the WUE (litres per kWh of IT energy) for the last full year, the
method (for example ISO/IEC 30134-9 or EN 50600-4-9), the type of cooling, and whether the site is in an area of water
stress. Say whether the figures include water used to generate the electricity
([builder](https://greenai.guide/tools/ai-procurement/)).

**Lower-carbon locations and timing** (`q-region-choice`; leading; api, custom, hosting; weight 1, [builder](https://greenai.guide/tools/ai-procurement/))
Can we choose to run our work in lower-carbon regions? Can work that is not urgent (such as batch processing or
training) be moved to times or places with cleaner electricity? Describe what you offer and any effect on price or
service levels.

**Efficiency built into the service** (`q-efficiency-practices`; standard; api, saas, custom; weight 2, [builder](https://greenai.guide/tools/ai-procurement/))
Describe the techniques you use to cut the computing needed per request, for example caching repeated answers,
batching, quantisation or distillation, limits on prompt and output length, and retrieval in place of very long
inputs. For AI agents, describe the limits on steps, tokens or spend per task, and how runaway loops are stopped.

**AI features we can switch off** (`q-defaults-optout`; starter; saas; weight 2, [builder](https://greenai.guide/tools/ai-procurement/))
Can our administrators switch off AI features, for all users or for groups, without losing other functions? Which AI
features run automatically by default (for example summaries generated whenever a document opens), and can those
defaults be changed?
Minimum: an administrator can switch AI features off.

**Usage and energy data for our account** (`q-customer-data`; standard; api, saas, custom, hosting; weight 2, [builder](https://greenai.guide/tools/ai-procurement/))
What usage information will you give us for our own account (for example requests, tokens, compute hours), and will you
include estimated energy and emissions? How often, in what format, and can we export it?
Minimum: account-level usage data at least once a year.

**Training disclosure for models** (`q-training-disclosure`; standard; api, custom; weight 1, [builder](https://greenai.guide/tools/ai-procurement/))
For the models used or delivered, give the training energy use and emissions, the hardware and where training took
place, or point us to a model card that does. For models you train or fine-tune for us, commit to reporting these for
our work.

**Energy as a design requirement** (`q-custom-design`; standard; custom; weight 3, [builder](https://greenai.guide/tools/ai-procurement/))
How will you treat energy use and running cost as requirements when you design and test the system for us? For
example: an energy or cost budget per task, comparing candidate models on energy as well as accuracy, and measuring
energy during acceptance testing.

**Hardware life, reuse and recycling** (`q-hardware-lifecycle`; standard; hosting, hardware; weight 2, [builder](https://greenai.guide/tools/ai-procurement/))
How long is hardware used before it is replaced, how is it kept well used, and what happens to it at the end: reuse,
refurbishment or recycling? How is data erased so that hardware can be reused?

**Energy efficiency of the hardware** (`q-device-efficiency`; standard; hardware; weight 2, [builder](https://greenai.guide/tools/ai-procurement/))
Give the idle and full-load power of the hardware offered and its performance per watt on a named, published benchmark
that matches the intended use (for example MLPerf Power for AI work). Describe the power management features and their
default settings.

**Embodied carbon** (`q-embodied`; leading; hosting, hardware; weight 2, [builder](https://greenai.guide/tools/ai-procurement/))
Give the embodied emissions (from manufacture and transport) of the main hardware used or offered, the method used,
and how you share those emissions across the work done, for example as the embodied term of a Software Carbon
Intensity score.

**Improvement plan** (`q-improvement-plan`; starter; all; weight 3, [builder](https://greenai.guide/tools/ai-procurement/))
Set out your plan to reduce the energy, emissions and (where relevant) water used per [unit] over the contract: the
targets, the actions, the dates, and how you will report progress to us each year.
Minimum: at least one measurable target per unit of work, with a date.

**Independent and comparable evidence** (`q-independent-evidence`; leading; all; weight 1, [builder](https://greenai.guide/tools/ai-procurement/))
What independent or comparable evidence supports your environmental figures? For example: published AI Energy Score
ratings for the models used, MLPerf Power results, a published Software Carbon Intensity score, external assurance of
your emissions reporting, or an ecolabel.

## Detailed reporting KPIs

Include only when the buyer will use the figures (for example for CSRD or Scope 3 reporting). Marking is pass/fail:
the supplier commits to report on this basis, or does not. Details from the
[builder](https://greenai.guide/tools/ai-procurement/).

| KPI (id; level; types) | Unit | Method and boundary in short | Frequency |
|---|---|---|---|
| Energy per unit (`kpi-energy-per-unit`; standard; api, saas, custom, hosting) | Wh per [unit] | Measured from server and accelerator telemetry where available, otherwise attributed or estimated by a stated rule; idle and reserved capacity shared by use; multiplied by the site's PUE. Excludes end-user devices and public internet. Each figure labelled measured, attributed or estimated | Quarterly, with monthly values; annual summary within 60 days of each contract year ([builder](https://greenai.guide/tools/ai-procurement/)) |
| Emissions per unit (`kpi-carbon-per-unit`; standard; same types) | g CO2e per [unit], location-based and market-based | Energy per unit times grid carbon intensity (hourly where available, data source named); market-based per GHG Protocol Scope 2; optionally an SCI score | Quarterly, with monthly values ([builder](https://greenai.guide/tools/ai-procurement/)) |
| Totals for our account (`kpi-account-totals`; standard; same types) | kWh; kg CO2e both bases | Per-unit figures times usage, same method and boundary. Always included with the per-unit KPIs, because per-unit figures can fall while the total rises | Quarterly, and annually within 60 days of the buyer's financial year end, in an open format ([builder](https://greenai.guide/tools/ai-procurement/)) |
| PUE per site (`kpi-pue`; standard; api, saas, hosting) | Ratio | Measured annual PUE to ISO/IEC 30134-2 or EN 50600-4-2, with category, boundary and period. Never a design PUE; never a fleet average | Annually ([builder](https://greenai.guide/tools/ai-procurement/)) |
| Water per site (`kpi-wue`; standard; api, saas, hosting) | WUE in litres per kWh of IT energy; water input in cubic metres | ISO/IEC 30134-9 or EN 50600-4-9, category stated, full year; say whether electricity-generation water is included | Annually ([builder](https://greenai.guide/tools/ai-procurement/)) |
| Renewable share per site (`kpi-renewable`; standard; api, saas, hosting) | Renewable energy factor, split by guarantees of origin, PPAs and on-site generation | ISO/IEC 30134-3 or EN 50600-4-3; hourly matched share if available | Annually ([builder](https://greenai.guide/tools/ai-procurement/)) |
| Hardware lifetime and end of life (`kpi-hardware`; leading; hosting, hardware) | Average service life; share reused, refurbished and recycled; embodied kg CO2e where known | From asset records; embodied emissions by a published life-cycle method | Annually and at contract end ([builder](https://greenai.guide/tools/ai-procurement/)) |

## Quick selection by buying type

At Standard level, without KPIs, the builder includes exactly the following (see the
[builder](https://greenai.guide/tools/ai-procurement/) for the exact list):

- **API or model service:** requirements for commitment, claims, regions, EU data centres, model energy information,
  carbon plan; questions on necessity, right-sizing, measurement, energy per unit, location/market carbon, hosting
  efficiency, water, efficiency practices, account data, training disclosure, improvement plan.
- **SaaS with AI features:** as for API but without training disclosure, plus switching AI features off.
- **Custom development or integration:** as for API but without EU data-centre reporting, plus energy as a design
  requirement.
- **Hosting or compute:** commitment, claims, regions, EU data centres, carbon plan; measurement, energy per unit,
  location/market carbon, hosting efficiency, water, account data, hardware lifecycle, improvement plan.
- **Hardware:** commitment, claims, carbon plan, ecodesign; measurement, hardware lifecycle, device efficiency,
  improvement plan.
