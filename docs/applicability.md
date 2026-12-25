# Applicability and dates

Start with Article 2, definitions in Article 3, intended purpose, the actual roles performed, risk classification and any relevant exclusions. A role or focus tag is a candidate filter, not a legal conclusion. An organization may have several roles for a single system.

## Role filters

Use `matching_roles` (JSON/CSV, Excel "Matching role tags", and CISO Assistant role implementation groups). The original `roles` field records the candidate regulatory roles for the item. The following inheritance is applied:

- A high-risk provider (`PROV`) inherits general provider (`PROV-ANY`) and provider/deployer (`ANY`) items.
- A high-risk deployer (`DEP`) inherits general deployer (`DEP-ANY`) and provider/deployer (`ANY`) items.
- A systemic-risk GPAI model provider (`GPAI-SR`) inherits ordinary GPAI provider (`GPAI`) items, including Articles 53 and 54.
- Public-sector and law-enforcement roles are additional filters, not substitutes for provider or deployer status. Select each actual role.
- Importers, distributors, authorized representatives and other operators should check scope, applicable source provisions and any additional roles. Tags are not a substitute for Article 2 and Article 25 analysis.

An AI model provider is not automatically an AI system provider. Transparency obligations may coexist with high-risk rules; do not use the risk class column as an exclusive scope filter. Check conditions even if an item matches the role.

## Dates and transition

`application_dates` is an array of date candidates with a condition, legal basis and status. `applies_from` is a convenience field only when one specified date is recorded; it is null for multiple dates, review-required dates or planning-only rows. Read `applies_from_note` and `applicability_conditions` even for a single date.

- Article 113(b) expressly names Chapter III Section 4 from 2 August 2025. Section 5 and Chapter IX fall under the general date rather than the newly deferred Sections 1–3; assess their row-specific operation, event triggers and interaction with high-risk obligations. A formal date is not an automatic operational due date.
- Chapter III Sections 1–3 (except Article 6(5)) apply from 2 December 2027 for Annex III and 2 August 2028 for Annex I. Article 2(2) limits direct application for Annex I Section B product systems.
- Article 111(2): existing high-risk systems placed on the market or put into service before the relevant date generally come into scope on significant design changes from that date. High-risk systems intended for public authorities have a 2 August 2030 compliance deadline.
- Article 111(1): specified Annex X large-scale IT systems placed on the market or put into service before 2 August 2027 must comply by 31 December 2030.
- Article 111(3): GPAI models on the market before 2 August 2025 must comply by 2 August 2027.
- Article 111(4): systems generating synthetic content on the market before 2 August 2026 must comply with Article 50(2) by 2 December 2026.
- Article 4a was introduced by the amendment in force on 27 July 2026. Its conditional permission and timing require review; it is not a universal duty to collect sensitive data.

Article 73 reporting clocks run from an incident/awareness and the relevant statutory trigger; the dates in this checklist are not the incident reporting clocks. Do not postpone preparation pending guidance or rely on date filters alone.

| Field | Use |
|---|---|
| `roles` | Candidate regulatory roles |
| `matching_roles` | Inherited candidate filters |
| `application_dates` | Conditional calendar dates, with source and status |
| `applies_from` | Single specified date when present; not an absolute deadline |
| `applicability_conditions` | Additional scope, transitional and exception checks |
| `review_status` | Identified interpretation/date issues, not legal sign-off |

The JSON also supplies `transition_rules` and per-row `transition_rule_refs` for the high-risk legacy cases in Article 111(1)–(2). These are additional conditional rules, not universal due dates.

The user must decide actual applicability and set internal target dates independently.
