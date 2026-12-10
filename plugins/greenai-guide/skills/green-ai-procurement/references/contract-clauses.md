# Contract clauses and the rules behind them

Clause wording from the greenai.guide [AI procurement criteria builder](https://greenai.guide/tools/ai-procurement/),
lightly shortened where noted. "Supplier" and "Buyer" are placeholders; replace "[unit]" with the functional unit.
These are a starting point, not legal advice: the buyer's legal or procurement team must adapt them to the contract
and the law that applies.

## Contents

- Choosing clauses
- The clauses
- Laws and standards the criteria point to
- Short-form clauses for a light contract

## Choosing clauses

| Clause (id) | Level | Applies to |
|---|---|---|
| Annual improvement plan and report (`cl-annual-report`) | starter | all |
| Improvement targets and recovery (`cl-improvement`) | starter | all |
| Environmental claims (`cl-claims`) | starter | all |
| Exit and portability (`cl-exit`) | starter | api, saas, custom, hosting |
| Access to usage and environmental data (`cl-data-access`) | standard | api, saas, custom, hosting |
| Where the work runs (`cl-location`) | standard | api, saas, custom, hosting |
| Model choice and switching off AI (`cl-model-choice`) | standard | api, saas, custom |
| Checks and review (`cl-rechecks`) | standard | all |
| End of life for hardware (`cl-end-of-life`) | standard | hosting, hardware |

## The clauses

### Annual improvement plan and report

Within 60 days of the end of each contract year, the Supplier will give the Buyer a short report on the environmental
performance of the service: progress against its improvement plan, the figures it has committed to provide, the
methods used, and an updated plan for the coming year. If the Supplier changes a measurement method, it will say so in
the report and restate the previous year's figures on the new basis
([builder](https://greenai.guide/tools/ai-procurement/)).

Why: keeps the bid's commitments alive for the contract, at low cost. Red flag: reporting "on request" only.

### Improvement targets and recovery

The figures the Supplier reports for the first contract year set the baseline. From the second contract year, the
improvement targets per [unit] agreed in the contract apply. If the Supplier misses a target, it will give the Buyer,
within 30 days of the annual report, a recovery plan with dated actions to get back on track, and report progress
against it. If the Supplier does not deliver an annual report when it is due, that is a breach of its reporting
obligations under this contract ([builder](https://greenai.guide/tools/ai-procurement/)).

Why: reports alone do not make a supplier improve. Red flags: targets only for company-wide totals or met only through
offsets; no consequence for a missed target or missing report. For setting the targets themselves, see
[green AI KPIs and OKRs](https://greenai.guide/practice/green-ai-kpis-and-okrs/).

### Access to usage and environmental data

The Supplier will give the Buyer access to usage and environmental data for the Buyer's account in an open,
machine-readable format (such as CSV or JSON), at the frequency agreed in the contract. The Buyer may use this data in
its own reporting. Data that the Supplier marks as commercially sensitive will be treated as confidential, but may be
shared with the Buyer's auditors and regulators.

Why: makes promised data usable for the buyer's reporting while protecting the supplier's confidential information.
Red flag: data only in dashboards that cannot be exported.

### Where the work runs

The Supplier will run the Buyer's workloads in the regions listed in the contract. It will give the Buyer at least
60 days' notice before moving them elsewhere, and will not move them to a region with a higher grid carbon intensity
without the Buyer's agreement, except in an emergency ([builder](https://greenai.guide/tools/ai-procurement/)).

Why: stops the footprint rising quietly after signature. Red flag: a right to move workloads anywhere without notice.

### Model choice and switching off AI

The Buyer may choose smaller or more efficient models where they meet the agreed quality levels, and may switch off AI
features it does not need, without penalty. If the Supplier replaces a model, it will tell the Buyer in advance and say
how the change affects energy use per unit.

Why: keeps the buyer in control of the biggest factor in AI energy use, which model runs and whether it runs at all.
Red flag: model changes without notice.

### Environmental claims

The Supplier will not describe the service to the Buyer, or the Buyer's use of it, as "green", "carbon neutral",
"sustainable" or similar unless it can provide the evidence for the claim on request, and will say clearly when a claim
relies on offsets or certificates.

Why: protects the buyer from repeating claims it cannot support. Red flag: the supplier wants to use the buyer's name
in green marketing without evidence. See [honest green claims](https://greenai.guide/practice/honest-green-claims/).

### Checks and review

Once a year, the Buyer may ask for the evidence behind any environmental figure or claim the Supplier has provided. If
a check finds a figure materially wrong, the Supplier will correct and restate it and pay the reasonable cost of the
check. The parties will review environmental performance each year, and may renegotiate if energy or emissions per unit
rise.

Why: lets the buyer check claims without being an expert. Red flag: no right to see evidence.

### Exit and portability

At the end of the contract, the Supplier will return the Buyer's data, configurations, prompts and, where the Buyer
paid for them, fine-tuned models and their documentation, in open formats, and will then delete the Buyer's data and
confirm the deletion in writing. Exit help will be provided at the rates in the contract.

Why: being able to leave lets the buyer move to a more efficient supplier later. Red flags: fine-tuned models the buyer
paid for that it cannot take away; exit fees not set in advance.

### End of life for hardware

When hardware used for, or supplied to, the Buyer is retired, the Supplier will offer it for reuse or refurbishment
before recycling, erase data using a recognised method, and recycle the rest in line with the e-waste law that
applies, providing certificates on request.

Why: reuse keeps the embodied carbon of hardware working for longer. Red flag: shredding by default.

## Laws and standards the criteria point to

Mention these only where they apply to the buyer, and check the current text: rules change. All points below are as
stated on the [builder page](https://greenai.guide/tools/ai-procurement/).

- **EU AI Act.** Since 2 August 2025, providers of general-purpose AI models must keep technical documentation that
  includes the model's known or estimated energy consumption (Article 53 and Annex XI). It goes to the AI Office and
  national authorities on request; what providers must pass to downstream businesses (Annex XII) does not include
  energy, so buyers need to ask ([builder](https://greenai.guide/tools/ai-procurement/)).
- **EU data-centre reporting.** Under Article 12 of the Energy Efficiency Directive and Delegated Regulation (EU)
  2024/1364, operators of EU data centres with at least 500 kW of installed IT power report energy, water and renewable
  energy data each year, from which PUE, WUE, the energy reuse factor and the renewable energy factor are calculated
  ([builder](https://greenai.guide/tools/ai-procurement/)).
- **EU sustainability reporting (CSRD and ESRS E1).** Companies in scope report energy and Scope 1, 2 and 3 emissions,
  with Scope 2 both location-based and market-based, so they need figures from suppliers: switch on detailed reporting.
  Check the current scope thresholds on the [builder page](https://greenai.guide/tools/ai-procurement/).
- **UK public contracts (Procurement Act 2023).** For public contracts above £5 million, a contracting authority must
  set, publish and assess at least three KPIs (sections 52 and 71), with exceptions; a green AI KPI such as energy or
  emissions per unit of service can be one of them ([builder](https://greenai.guide/tools/ai-procurement/)).
- **UK central government (PPN 006).** Bidders for contracts above £5 million a year (including VAT) must provide a
  Carbon Reduction Plan, updated at least annually ([builder](https://greenai.guide/tools/ai-procurement/)).
- **Standards.** PUE, WUE and the renewable energy factor are defined in the ISO/IEC 30134 series (matching EN 50600-4).
  The Software Carbon Intensity specification is ISO/IEC 21031:2024; the Green Software Foundation's SCI for AI extends
  it to AI systems. Hugging Face's AI Energy Score rates models by GPU energy per 1,000 queries on a standard test
  ([builder](https://greenai.guide/tools/ai-procurement/)).
- **EU green public procurement.** The European Commission's voluntary GPP criteria for data centres, server rooms and
  cloud services are a useful companion for hosting contracts.
- **Green claims to consumers (EU).** Directive (EU) 2024/825 bans generic environmental claims to consumers unless the
  trader can show recognised excellent environmental performance
  ([greenai.guide](https://greenai.guide/how-do-i/spot-greenwashing-in-ai-marketing/)).

## Short-form clauses for a light contract

For small purchases, the [sustainable AI procurement](https://greenai.guide/practice/sustainable-ai-procurement/) guide
lists one-line versions to adapt with the legal team:

- **Reporting:** energy and location-based and market-based emissions for the customer's usage at least quarterly,
  with method and boundary stated.
- **Method changes:** notice of any change in measurement method, with prior figures restated on the new basis.
- **Location:** workloads run in named regions; moves to higher-carbon regions need notice.
- **Model choice:** the customer may select smaller or more efficient models where they meet the agreed quality.
- **Defaults and opt-outs:** AI features not in scope can be disabled for the customer's users.
- **Claims:** no "green" or "carbon neutral" descriptions without the evidence set out in the contract.
- **Review:** annual review, with the right to renegotiate if figures rise per unit of use.
- **End of life:** data deletion and hardware disposal follow stated environmental standards.
