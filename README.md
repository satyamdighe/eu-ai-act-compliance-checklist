# EU AI Act Compliance Checklist

A practical, open-source checklist to help security, privacy, risk, compliance and product teams assess the EU AI Act after the Digital Omnibus on AI.

**174 assessment items · 12 focus areas · 49 articles covered**

Version 1.0.0. See the [release downloads](https://github.com/satyamdighe/eu-ai-act-compliance-checklist/releases/tag/v1.0.0). The checklist includes regulatory requirements, implementation controls, optional compliance routes and planning references. It is not a legal opinion, certification, or demonstration of compliance. The checklist contains 37 rows with identified interpretation or application-date review flags; unflagged rows are not legally signed off.

## Choose a format

| Format | Get the file | Best for |
|---|---|---|
| Excel | [Download checklist](dist/excel/EU-AI-Act-Compliance-Checklist.xlsx?raw=true) | Working assessment and evidence tracking |
| CISO Assistant | [YAML library](dist/ciso-assistant/eu-ai-act-2024-1689.yaml?raw=true) · [Source workbook](dist/ciso-assistant/eu-ai-act-2024-1689.xlsx?raw=true) | GRC assessment |
| JSON | [Checklist](data/eu-ai-act.checklist.json?raw=true) · [Schema](data/eu-ai-act.schema.json?raw=true) | Integration and automation |
| CSV | [Download CSV](dist/csv/eu-ai-act-checklist.csv?raw=true) | Spreadsheet or GRC import |

JSON and CSV are tool-neutral formats; import or transform them to fit your system. The CISO Assistant export follows the v2 library structure; a live import of this update remains to be validated.

## How to use it

1. Identify your AI systems and models, intended purposes and regulatory roles.
2. Determine which risk classifications and other obligations may apply.
3. Filter by matching role and focus area. Check each item's scope, exceptions and application dates. Independently assess Article 25 role transitions: a general deployer converting a non-high-risk system to high-risk can miss AIA.Art25.1 in role-only filtering.
4. Confirm applicability, assign an owner and assess the evidence.
5. Track gaps and remediation. Review both Excel assessment sheets, including Conformity and Monitoring.

The checklist tags 48 items for information and cybersecurity and 34 for data privacy and protection. Focus areas can overlap.

## When does it apply?

| Date | Key milestone |
|---|---|
| 2 Feb 2025 | Original prohibitions and AI literacy |
| 2 Aug 2025 | GPAI rules, governance and most penalties |
| 2 Aug 2026 | General application, including Article 50 transparency |
| 2 Dec 2026 | Additional prohibitions and transitional synthetic-content marking deadline |
| 2 Aug 2027 | GPAI models placed on the market before 2 Aug 2025 |
| 2 Dec 2027 | Chapter III Sections 1–3 for Annex III high-risk systems |
| 2 Aug 2028 | Chapter III Sections 1–3 for Annex I high-risk systems |

These are milestones, not a blanket calendar for every system. Article 111 transitional rules, Article 2(2) sector scope, and event-driven obligations can change applicability. See [applicability guidance](docs/applicability.md).

## Methodology and limitations

- Each item includes its legal reference, candidate roles, focus areas, relevant dates and suggested evidence.
- Implementation controls and optional routes are distinct from direct statutory requirements.
- Dates requiring interpretation are flagged. A missing single date does not mean an item is inactive.
- Suggested owners, evidence and framework mappings need qualified review. Mappings are indicative and incomplete.
- The checklist covers selected operator-facing provisions. It does not establish full legal coverage.

Read the [methodology](docs/methodology.md), [coverage notes](docs/coverage.md), [legal qualifications and review register](docs/legal-qualifications.md), [worked bank and fintech example](docs/bank-example.md) and [integration and build guide](docs/integrations.md).

The adopting organization remains responsible for assessing its own legal obligations, applicability, and evidence, and for obtaining qualified advice on unresolved questions. This resource is not a substitute for legal review; refer to the applicable license terms and mandatory law for warranties and liability.

**Sources:** [AI Act (EU) 2024/1689](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng) · [Digital Omnibus (EU) 2026/1744](https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng) · [Consolidated reference, 27 July 2026](https://eur-lex.europa.eu/eli/reg/2024/1689/2026-07-27/eng). The Official Journal acts are the authentic legal texts.

## Contribute

Found an incorrect date, missing requirement, or a better evidence suggestion? [Open an issue](https://github.com/satyamdighe/eu-ai-act-compliance-checklist/issues/new) or see [CONTRIBUTING.md](CONTRIBUTING.md).

Maintained by [Satyam Dighe](https://github.com/satyamdighe).

Content: [CC BY 4.0](LICENSE-CONTENT.txt) · Code: [MIT](LICENSE-CODE). Underlying EU legal text is reused under Commission Decision 2011/833/EU.
