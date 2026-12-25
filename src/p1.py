from core import *

OMN = "Amended by Regulation (EU) 2026/1744 (Digital Omnibus on AI)."

# ---------------- Chapter I ----------------
H(1, "AIA.CH1", "Chapter I: General provisions")
H(2, "AIA.Art2-3", "Articles 2 and 3: Scope and role determination")
ctx(risk="ALL", applies=D_2025_02, roles=["ANY"], owner="AI Governance Lead", focus=["GOV"])
Q("AIA.Art2.1", "Article 2(1), Article 3", "Determine whether the Act applies and in which role",
  "Establish whether the organisation is a provider, deployer, importer, distributor, product manufacturer or authorised representative of AI systems or general-purpose AI models used in the Union, including where the output of a third-country system is used in the Union.",
  ["Role determination memo per AI system and model, signed by Legal", "AI system inventory with role, market and intended purpose", "Scope decision log with date and approver"],
  roles=["ANY"], owner="Legal", imp="mandatory",
  maps={"iso42001": "Cl. 4.1, 4.3", "nist": "GOVERN 1.1, MAP 1.1"},
  note="Role tags in this checklist are a starting point. Adjust them to the organisation's own structure.")
Q("AIA.Art2.2", "Article 2(3)", "Record applicable exclusions",
  "Document where an AI system falls outside the Act, for example systems used exclusively for military, defence or national security purposes, or outside Union law.",
  ["Exclusion assessment per system with legal reasoning", "Legal sign-off and review date"],
  roles=["ANY"], owner="Legal", imp="recommended", maps={"iso42001": "Cl. 4.3"})
Q("AIA.Art2.3", "Article 2(7)", "Keep personal data law applicable alongside the Act",
  "Treat Union data protection law (GDPR, EUDPR, ePrivacy, Law Enforcement Directive) as continuing to apply to personal data processed in connection with AI obligations. The Act does not displace it, subject to Articles 4a and 59.",
  ["Mapping of AI Act obligations to GDPR processing activities", "DPO review of AI inventory for personal data use", "Records of processing activities updated for AI systems"],
  roles=["ANY"], focus=["PRIV"], owner="DPO", maps={"gdpr": "Art. 5, 6, 30", "iso27001": "A.5.34"},
  note=OMN + " Article 2(7) now refers to Article 4a as well as Article 59.")

H(2, "AIA.Art4", "Article 4: AI literacy")
Q("AIA.Art4.1", "Article 4(1)", "Support AI literacy of staff and persons operating AI systems",
  "Providers and deployers take measures to support the development of AI literacy of staff and other persons operating or using AI systems on their behalf, considering their knowledge, experience, education, training, the context of use and the people affected. The obligation does not require guaranteeing a specific level of literacy for any individual.",
  ["AI literacy programme with role-based curriculum", "Training completion records by role", "Competence needs analysis for AI operators and reviewers", "Awareness material on AI risks, including security and privacy"],
  focus=["LIT", "GOV"], roles=["ANY"], owner="HR",
  maps={"iso27001": "A.6.3", "iso42001": "Cl. 7.2, 7.3; Annex A.4.6", "nist": "GOVERN 2.2"},
  note=OMN + " The original text required measures to ensure a sufficient level of AI literacy. The amended text requires measures to support development of AI literacy.")

H(2, "AIA.Art4a", "Article 4a: Special categories of personal data for bias detection")
ctx(risk="ALL", applies="2026-07-27 (amendment in force; confirm application date)", roles=["PROV", "DEP"], owner="DPO", focus=["PRIV", "DATA"])
Q("AIA.Art4a.1", "Article 4a(1)(a), 4a(2)", "Gate processing of special-category data for bias detection",
  "Exceptionally process special categories of personal data for bias detection and correction only where strictly necessary and other data, including synthetic or anonymised data, cannot achieve the purpose. High-risk providers follow paragraph 1; other providers and deployers follow paragraph 2, including its additional harm or discrimination conditions. All safeguards and applicable data protection law must be met. This is not a duty to perform bias detection.",
  ["Necessity assessment explaining why synthetic or anonymised data is insufficient", "GDPR Article 9 condition and legal basis record", "DPIA covering the bias-detection processing"],
  maps={"gdpr": "Art. 9, 35", "iso42001": "Annex A.7.2, A.7.4", "iso27001": "A.5.34"},
  note=OMN + " Moved from former Article 10(5). Paragraph 2 extends the possibility to providers and deployers of other AI systems, and to deployers of high-risk systems, with the same conditions.")
Q("AIA.Art4a.2", "Article 4a(1)(b), 4a(2)", "Apply technical limits, pseudonymisation and state-of-the-art security",
  "Apply technical limitations on re-use of the special-category data and state-of-the-art security and privacy-preserving measures, including pseudonymisation.",
  ["Pseudonymisation design and key management procedure", "Technical controls on re-use (access, export, copy restrictions)", "Security assessment of the bias-testing environment"],
  focus=["CYB", "PRIV"], owner="CISO", maps={"gdpr": "Art. 25, 32", "iso27001": "A.8.11, A.8.24, A.8.3"})
Q("AIA.Art4a.3", "Article 4a(1)(c), 4a(2)", "Control and document access to the data",
  "Secure and protect the data, with strict access controls, documented access, confidentiality obligations and only authorised persons having access.",
  ["Access control list and approval records", "Access logs reviewed periodically", "Signed confidentiality undertakings of authorised persons"],
  focus=["CYB", "PRIV"], owner="CISO", maps={"gdpr": "Art. 32", "iso27001": "A.5.15, A.5.18, A.8.3, A.8.15"})
Q("AIA.Art4a.4", "Article 4a(1)(d), 4a(2)", "Prevent onward transfer or access by other parties",
  "Ensure the special-category data are not transmitted, transferred or otherwise accessed by other parties.",
  ["Data flow diagram showing no external transfer", "DLP or egress control configuration", "Contractual restriction on processors and vendors"],
  focus=["CYB", "PRIV"], owner="CISO", maps={"gdpr": "Art. 28, 44", "iso27001": "A.8.12, A.5.14"})
Q("AIA.Art4a.5", "Article 4a(1)(e), 4a(2)", "Delete the data after bias correction or retention end",
  "Delete the special-category data once the bias has been corrected or the retention period ends, whichever comes first.",
  ["Retention rule for bias-testing data", "Deletion log or certificate", "Scheduled deletion job configuration"],
  focus=["PRIV"], owner="DPO", maps={"gdpr": "Art. 5(1)(e)", "iso27001": "A.8.10"})
Q("AIA.Art4a.6", "Article 4a(1)(f), 4a(2)", "Record the necessity reasons in the records of processing",
  "Include in the records of processing activities the reasons why processing special-category data was strictly necessary and why other data could not achieve the objective.",
  ["Updated ROPA entry with necessity reasons", "DPO review record"],
  focus=["PRIV", "DOC"], owner="DPO", maps={"gdpr": "Art. 30"})

# ---------------- Chapter II ----------------
H(1, "AIA.CH2", "Chapter II: Prohibited AI practices")
H(2, "AIA.Art5", "Article 5: Prohibited AI practices")
ctx(risk="PROHIBITED", applies=D_2025_02, roles=["ANY"], owner="Compliance", focus=["PROH", "RIGHTS"])
pro_ev = ["Prohibited-practice screening checklist completed for the system", "Legal opinion where the use case is borderline", "AI intake or procurement gate that blocks prohibited use cases"]
Q("AIA.Art5.1a", "Article 5(1)(a)", "Do not use subliminal or manipulative techniques causing significant harm",
  "Do not place on the market, put into service or use an AI system deploying subliminal, purposefully manipulative or deceptive techniques that materially distort behaviour and cause or are likely to cause significant harm.",
  pro_ev, maps={"iso42001": "Annex A.5.2, A.9.3", "nist": "MAP 1.5"})
Q("AIA.Art5.1b", "Article 5(1)(b)", "Do not exploit vulnerabilities of persons",
  "Do not use AI that exploits vulnerabilities due to age, disability or a specific social or economic situation to materially distort behaviour in a way likely to cause significant harm.",
  pro_ev, maps={"iso42001": "Annex A.5.2"})
Q("AIA.Art5.1c", "Article 5(1)(c)", "Do not use social scoring",
  "Do not use AI for evaluating or classifying persons over time based on social behaviour or personal characteristics, where the score leads to detrimental treatment in unrelated contexts or unjustified or disproportionate treatment.",
  pro_ev, maps={"iso42001": "Annex A.5.2"})
Q("AIA.Art5.1d", "Article 5(1)(d)", "Do not predict criminal offences from profiling alone",
  "Do not use AI to assess or predict the risk of a person committing a criminal offence based solely on profiling or personality traits. Systems that support human assessment grounded in objective, verifiable facts are not covered.",
  pro_ev, focus=["PROH", "PRIV"], maps={"gdpr": "Art. 22, 10"})
Q("AIA.Art5.1e", "Article 5(1)(e)", "Do not build facial recognition databases by untargeted scraping",
  "Do not use AI that creates or expands facial recognition databases through untargeted scraping of facial images from the internet or CCTV footage.",
  pro_ev, focus=["PROH", "PRIV"], maps={"gdpr": "Art. 5, 6, 9"})
Q("AIA.Art5.1f", "Article 5(1)(f)", "Do not infer emotions in the workplace or education",
  "Do not use AI to infer emotions of a person in workplaces or education institutions, except for medical or safety reasons.",
  pro_ev, focus=["PROH", "PRIV"], maps={"gdpr": "Art. 5, 6, 9, 88"})
Q("AIA.Art5.1g", "Article 5(1)(g)", "Do not use biometric categorisation to infer sensitive attributes",
  "Do not use biometric categorisation systems that infer race, political opinions, trade union membership, religious or philosophical beliefs, sex life or sexual orientation. Labelling or filtering lawfully acquired biometric datasets, and law enforcement categorisation, are not covered.",
  pro_ev, focus=["PROH", "PRIV"], maps={"gdpr": "Art. 9"})
Q("AIA.Art5.1h", "Article 5(1)(h), 5(2) to 5(5)", "Restrict real-time remote biometric identification for law enforcement",
  "Use real-time remote biometric identification in publicly accessible spaces for law enforcement only for the narrow objectives listed, with a fundamental rights impact assessment, registration, prior judicial or independent authorisation (urgent cases within 24 hours), and notification of each use to the market surveillance and data protection authorities.",
  ["Fundamental rights impact assessment under Article 27", "Prior authorisation decisions and urgency requests", "Notification records to market surveillance and data protection authorities", "Registration record in the EU database"],
  roles=["LEA"], owner="Legal", focus=["PROH", "PRIV", "RIGHTS"], maps={"gdpr": "Art. 9; Directive (EU) 2016/680 Art. 10"},
  note="Applies to law enforcement. Member States may lay down national rules. Interpretation needed for non-law-enforcement users, who face the GDPR instead.")
Q("AIA.Art5.1ba", "Article 5(1)(ba), 5(1a), 5(1b)", "Do not generate non-consensual intimate imagery",
  "Do not place on the market, put into service or use an AI system that generates or manipulates realistic images, video or audio of an identifiable person's intimate parts or sexually explicit activity without that person's explicit consent. Providers are caught where this is the intended purpose or a reasonably foreseeable, reproducible outcome without adequate safeguards.",
  pro_ev + ["Technical safety measures preventing generation (filters, classifiers) with test results", "Misuse reporting and correction procedure"],
  focus=["PROH", "PRIV", "CYB"], applies=D_2026_12, maps={"gdpr": "Art. 5, 6, 9"},
  note="New prohibition inserted by Regulation (EU) 2026/1744. Applies from 2 December 2026.")
Q("AIA.Art5.1bb", "Article 5(1)(bb), 5(1a)", "Do not generate child sexual abuse material",
  "Do not place on the market, put into service or use an AI system that generates or manipulates material or performance within the meaning of Article 2, points (c) and (e), of Directive 2011/93/EU, except where a without-right defence applies under national law.",
  pro_ev + ["Technical safeguards against generation with red-team results", "Escalation and law-enforcement referral procedure"],
  focus=["PROH", "CYB"], applies=D_2026_12,
  note="New prohibition inserted by Regulation (EU) 2026/1744. Applies from 2 December 2026.")

