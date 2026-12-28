# Worked example: Bank and fintech in the EU

Illustrative only. Assume a bank operating in the EU and assess each AI system separately by intended purpose, actual role and deployment facts. These are candidate checks, not final legal classifications or determinations of compliance. Refer to the Official Journal sources and the [legal qualifications](legal-qualifications.md).

## 1. Inventory and scope

| Use case | Starting point for assessment |
|---|---|
| Internal policy assistant | General provider/deployer obligations where applicable, including AI literacy; examine interaction transparency and data access. Not automatically an Annex III high-risk system. |
| Financial-fraud detection | Annex III point 5(b) specifically excludes financial-fraud detection from that creditworthiness category. Check other purposes and relevant law; this is not an exemption from the entire Act. |
| AI-assisted retail credit decisions | Annex III point 5(b) covers assessment of natural persons' creditworthiness or credit scores. For an AI system materially influencing lending decisions, start from high-risk classification under Article 6(2), check Article 6(3) and document any justified exception. |
| Agent executing payment instructions | Examine the exact intended purpose, scope and authority of the agent. Payment execution alone is not a high-risk category in Annex III. Set transaction, approval and intervention controls based on operational and financial risk; assess any applicable financial-services and privacy law separately. |

## 2. Determine provider and deployer roles

Assume a fintech develops an AI credit-scoring system, places it on the EU market under its own name and a bank uses it as supplied to assess individual loan applications. If the system is classified as high-risk, the two organizations may have different obligations:

| Fintech (provider) | Bank (deployer) |
|---|---|
| AI risk management (Article 9) | Human oversight (Article 26) |
| Technical documentation (Article 11) | Retention of automatically generated logs under bank control for at least six months, unless applicable law provides otherwise (Article 26) |
| Applicable conformity assessment (Article 43) | Fundamental rights impact assessment before first use (Article 27) |

This is an illustrative selection, not a complete list of duties. A fintech using its own system for lending may also have deployer obligations. If the bank uses a vendor's high-risk credit system as supplied, the deployer role is a plausible starting point. If it develops and puts a system into service under its own name, or changes an existing system in a manner captured by Article 25, provider obligations may also arise. Examine the actual facts, contractual allocation where legally relevant, modifications, intended purpose and market placement. Do not assume that outsourcing removes obligations.

Use `DEP` for candidate high-risk deployer rows and `PROV` when provider duties may apply. Add any other actual roles. When screening a general deployer whose changes may make it a high-risk provider, inspect AIA.Art25.1 separately: matching-role tags do not cover every role-transition scenario. The filter is not a legal classifier.

## 3. Example assessment for AI-assisted credit decisions

| Candidate checklist item | Assessment question | Illustrative evidence |
|---|---|---|
| AIA.Art4.1 | Are the people operating or overseeing AI adequately AI-literate for their roles? | Training records and role-specific competence assessment |
| AIA.Art25.1 | Does the bank become a provider in the actual configuration? | Role and intended-purpose assessment, vendor documentation, change history |
| AIA.Art26.1–4 | Can the bank use the system as instructed, provide competent oversight, check input data where it controls them, and monitor and suspend unsafe use? | Instructions, oversight procedure, representative-input assessment, monitoring and escalation records |
| AIA.Art26.7 | Are logs under the bank's control retained as required, taking into account applicable privacy and financial-services rules? | Log policy, retention configuration, access and integrity controls |
| AIA.Art26.10, Art26.12 | Has the bank assessed any applicable DPIA and informed affected people of high-risk AI use where required? | DPIA record, customer notices |
| AIA.Art27.1–5 | Is the applicable fundamental-rights impact assessment complete, including authority notification where required? | FRIA, risk and oversight records; DPIA cross-references where allowed |
| AIA.Art86.1 | Is there a process for responding to requests for individual decision explanations where the statutory conditions are met? | Request process, decision records, sample explanations |
| AIA.Art26.5, Art73.1–7 | Have the parties established who reports what, to whom and when, including applicable financial-sector reporting? | Responsibility matrix, incident criteria, reporting playbook, vendor escalation path |

Assess provider items separately where the bank is a provider, including risk management, data governance, technical documentation, conformity and post-market monitoring. The evidence in this table is illustrative; no item is satisfied simply because a document exists.

## 4. Timing and decisions

Chapter III Sections 1–3 generally apply to Annex III high-risk systems from 2 December 2027, except Article 6(5). Check Article 111 for earlier deployments and design changes. Do not use that date to delay obligations already applicable under other provisions or laws. Conformity, monitoring and incident reporting have separate formal and operative conditions.

Questions about Article 6 exceptions, provider/deployer status, special-category data for bias testing, legacy treatment, individual explanation rights and sector-specific reporting require more deliberate legal validation. Escalate to the bank's responsible legal, compliance and data protection functions.

Reuse existing governance and control evidence where it is suitable, while assessing gaps. Completion of this example or of checklist rows does not establish compliance.

Sources: [AI Act (EU) 2024/1689](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng), [Digital Omnibus (EU) 2026/1744](https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng).
