# Legal qualifications and review register

Reviewed against the Official Journal texts on 28 December 2026. This is a source-based practitioner review, not an independent legal opinion or sign-off. The 37 existing `review_required` rows remain flagged. This note distinguishes points supported directly by legislation from matters requiring more deliberate legal validation in a specific deployment. It does not establish that any unflagged row is legally validated.

## Source-level clarifications

- **Dates (Article 113):** The amended text defers Chapter III Sections 1–3, except Article 6(5), to 2 December 2027 for Annex III and 2 August 2028 for Annex I high-risk systems. Section 4 has a separately specified date; Section 5 and Chapter IX remain subject to the general application date. Do not interpret a formal date as an unconditional operational deadline. Consider scope, transitional rules, dependencies and event triggers.
- **Transition (Article 111):** Paragraph 2 makes significant design changes from the relevant Chapter III application date material for pre-existing high-risk systems, subject to its exceptions and the public-authority deadline. Paragraphs 1, 3 and 4 contain distinct rules for specified Annex X IT systems, pre-existing GPAI models and synthetic-content marking, respectively. Record market placement/service dates and actual changes; do not presume grandfathering.
- **Bias testing (Article 4a):** This is a conditional permission, not a universal obligation to collect sensitive data. Paragraph 1 concerns high-risk providers; paragraph 2 extends permission conditionally to other providers and deployers, including high-risk deployers. All safeguards and applicable data protection law remain relevant. Counsel/DPO should establish the actual lawful basis, necessity, safeguards, and applicability timing.
- **Credit scoring (Annex III 5(b), Articles 6 and 27):** AI used to assess individual creditworthiness or credit scores is listed under Annex III, with the stated exception for financial-fraud detection. Assess the Article 6(3) derogation; Annex III systems profiling natural persons remain high-risk. Deployers of applicable high-risk credit-scoring systems fall within the fundamental-rights impact assessment requirement. Article 27(4) permits reuse of relevant DPIA material, not automatic equivalence.
- **Explanations (Article 86):** Assess whether an individual decision uses output from an Annex III high-risk system other than point 2, has legal or similarly significant effects, and satisfies the remaining statutory conditions. Separate the right from generic model explainability. Validate the interaction with other Union law and any lawful restrictions.
- **Real-world testing (Article 60a):** Applies to the specific Annex I Section B testing route where a Member State permits testing under an applicable framework. This provision is not converted into checklist items in v1.0.0; assess separately when relevant.

## Open review groups

The following entries cover all 37 row-level review flags in the v1.0.0 dataset. Grouping is for review convenience; use the exact row annotations and source provisions in the data. All groups remain open for qualified review, including where a textual baseline has been verified.

| Rows (stable checklist IDs, abbreviated after AIA.) | Count | Qualification / question for validation |
|---|---:|---|
| Art4a.1–6 | 6 | Article 4a conditions, timing after amendment, GDPR lawful basis and special-category safeguards. |
| Art5.1h | 1 | Scope of biometric prohibition, exceptions, authorisation and local legal restrictions. |
| Art10.8, Art10.9, Art12.4, Art26.14 | 4 | Distinguish derived security and privacy implementation practices from express duties; validate suitability, role and evidence. |
| Art43.1–3, Art47.1, Art48.1, Art49.1–2 | 7 | Conformity route, registration, modifications, sectoral scope and operative timing alongside Chapter III and Article 111. |
| Art72.1–4, Art73.1–7 | 11 | Post-market monitoring and incident-reporting duties; determine actual roles, triggers, deadline, recipient, and applicable sector-specific limitations including Article 73(9). Article 72(4) offers conditional integration into sector monitoring; this does not establish automatic equivalence or remove other applicable reporting duties. |
| Art86.1 | 1 | Individual explanation right, its limits, interaction with existing Union-law rights and formal versus operative application. |
| Art40.1, Art42.1–2, Art79.1, Art83.1, Art85.1, Art87.1 | 7 | Standards and specifications, presumptions of conformity, scope of corrective action, complaint and whistleblowing mechanisms, and timing. |
| **Total** | **37** | No flags cleared by this note. |

Cross-cutting limitations requiring separate validation: Article 111 transitions; omitted Article 60a and other unconverted provisions; national implementing rules; indicative ISO/IEC, NIST AI RMF and GDPR mappings; any later changes to legislation, standards or guidance. No mapping constitutes an equivalence determination.

## How to record a qualification

For each potentially applicable row, record the system and intended purpose, role, source provision and version, applicable date/transition, known conditions, unresolved question, responsible reviewer, evidence and review outcome/date. Keep applicability pending rather than marking a row not applicable solely because interpretation remains open. A review flag is not permission to defer mandatory duties.

## Responsibility

This open-source resource is provided for information and assessment planning. It is not legal advice, an authoritative interpretation, a conformity assessment, a certification or a guarantee of compliance. The adopting organization is responsible for determining its legal obligations, validating applicability and evidence, and obtaining competent legal/sectoral advice where necessary. The authors do not undertake an organization's compliance assessment or assume its regulatory responsibilities by providing this resource. Applicable license terms and mandatory law govern any warranties and liability; open-source publication does not itself eliminate liability.

## Official sources

- [Regulation (EU) 2024/1689, Official Journal](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng)
- [Regulation (EU) 2026/1744, Digital Omnibus on AI, Official Journal](https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng)
- [Consolidated reference, 27 July 2026](https://eur-lex.europa.eu/eli/reg/2024/1689/2026-07-27/eng) (documentation aid; Official Journal acts are authoritative).
