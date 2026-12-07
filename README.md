# EU AI Act compliance checklist

Obligation-level checklist for Regulation (EU) 2024/1689 (the AI Act), amended by Regulation (EU) 2026/1744 (Digital Omnibus on AI). It is tagged by role, risk class and focus area, with Information & Cyber Security and Data Privacy & Protection as headline filters.

Status: version 1.0.0. Reviewed by the author. Private repository, not yet published.

This is an unofficial aid and not legal advice. Suggested evidence, owners, role tags and framework mappings are suggestions that need review by qualified people before you rely on them.

## What is in this repository

| Path | What it is | Use it for |
|---|---|---|
| `data/eu-ai-act.checklist.json` | Neutral JSON with taxonomy, timeline, coverage and 174 assessable requirements | Import or transform for any GRC tool |
| `data/eu-ai-act.schema.json` | JSON Schema (draft 2020-12) for the file above | Validate your own edits |
| `dist/ciso-assistant/eu-ai-act-2024-1689.yaml` and `.xlsx` | CISO Assistant v2 library. Roles, focus areas and risk classes are implementation groups | Import into CISO Assistant |
| `dist/excel/EU-AI-Act-Compliance-Checklist.xlsx` | Working checklist with Summary, Checklist, Conformity and Monitoring, Evidence Register, Timeline, Role Map, Source and Notes | Run the assessment |
| `dist/csv/eu-ai-act-checklist.csv` | Flat CSV, UTF-8 with BOM | Spreadsheet or tool import |
| `src/` | Data modules and the build script | Rebuild or extend |

Rebuild everything with `pip install openpyxl` then `python src/build.py` from the repository root.

## Source

- Primary source: [Regulation (EU) 2024/1689 on EUR-Lex](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng), Official Journal 12 July 2024.
- Amending act: [Regulation (EU) 2026/1744 (Digital Omnibus on AI)](https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng), published 24 July 2026, in force 27 July 2026.
- The checklist uses the amended text. Rows changed by the Omnibus say so in the note field.

## Application dates used

| Date | What applies |
|---|---|
| 2025-02-02 | Scope, AI literacy (Art. 4), prohibited practices (Art. 5) |
| 2025-08-02 | General-purpose AI model obligations (Chapter V), governance, most penalties |
| 2026-08-02 | Transparency (Art. 50) and general application date |
| 2026-12-02 | New Art. 5 prohibitions on intimate imagery and child sexual abuse material. Legacy generative systems must comply with Art. 50(2) marking |
| 2027-08-02 | General-purpose AI models placed on the market before 2025-08-02 must comply |
| 2027-12-02 | High-risk requirements for Annex III systems |
| 2028-08-02 | High-risk requirements for Annex I systems |

The Timeline sheet and the `timeline` array in the JSON hold the full list and legal basis. Check the dates against the consolidated text before you publish or rely on them.

## How rows are tagged

- Roles: provider, deployer, importer, distributor, authorised representative, GPAI provider, GPAI provider with systemic risk, any operator, public body, law enforcement. These are suggested tags. Change them to fit your organisation, and record your equivalents on the Role Map sheet.
- Risk class: all systems, prohibited, high-risk, transparency, GPAI, GPAI with systemic risk.
- Focus areas (12): Information & Cyber Security, Data Privacy & Protection, AI Governance & Risk Management, Data Governance & Quality, Transparency & Human Oversight, Documentation & Record-keeping, Incident Management & Post-market Monitoring, Conformity, Registration & Authority Cooperation, Supply Chain & Third Parties, AI Literacy & Training, Prohibited Practices, Fundamental Rights & Non-discrimination. The first one listed on a row is its primary focus.
- Mappings to ISO/IEC 27001:2022, ISO/IEC 42001:2023, NIST AI RMF 1.0 and GDPR are indicative and for reviewer validation.

Rows tagged Any, Provider of any AI system or Deployer of any AI system apply to many roles. When you filter by role, include those tags too.

## Importing into CISO Assistant

1. Use `dist/ciso-assistant/eu-ai-act-2024-1689.yaml` (built from the `.xlsx` with the upstream `convert_library_v2.py` and checked with `check_library_v2.py`).
2. In CISO Assistant, go to the library import page and upload the YAML.
3. When you create an audit, select implementation groups such as `role_PROV`, `focus_CYB` or `focus_PRIV` to scope it.

## Separate sheet in the Excel file

Art. 43 to 49 and Art. 72 to 86 (22 rows) are on the Conformity and Monitoring sheet, not the main Checklist sheet. Each row has a "Why this row is on this sheet" column. The two reasons are: their application date is not explicit after Regulation (EU) 2026/1744, because Chapter III Section 5 and Chapter IX are not named in the amended Art. 113(3)(c); and they are sequenced behind the high-risk requirements or triggered by events or authorities rather than planned work. The Summary sheet counts both sheets. The JSON, CISO Assistant library and CSV still contain all 174 rows in one list. Art. 40, 42 and 87 stay on the main sheet because they sit outside those ranges.

## Points that need a legal view

- Chapter III Sections 4 and 5 and Chapter IX (Articles 43 to 49, 72, 73, 86) are not named in the amended Art. 113(3)(c). Their formal date is 2026-08-02 but they operate only for high-risk systems. Those rows are marked "Interpretation needed".
- Art. 4a applies from entry into force of the Omnibus per its text. Confirm the application date for your case.

## Coverage

Rows exist for operator obligations in Articles 2, 4, 4a, 5, 6, 8 to 27, 40, 42, 43, 47 to 55, 59 to 61, 72, 73, 79, 83, 85 to 87, 99 and 111, plus the dates in Art. 113. Provisions deliberately not converted are listed in the JSON `coverage` block and on the Source and Notes sheet. They are definitions, authority and Commission duties, notified body rules, penalties set by Member States, and the amending articles 102 to 110.

## License

Checklist content is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) (see `LICENSE-CONTENT.txt`). Scripts in `src/` are under the MIT License (see `LICENSE-CODE`). The underlying legal text is (c) European Union, reused under Commission Decision 2011/833/EU.
