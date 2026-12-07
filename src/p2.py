from core import *

OMN = "Amended by Regulation (EU) 2026/1744 (Digital Omnibus on AI)."

H(1, "AIA.CH3", "Chapter III: High-risk AI systems")
H(2, "AIA.Art6", "Article 6: Classification of high-risk AI systems")
ctx(risk="HIGH", applies=D_HR, roles=["PROV"], owner="AI Governance Lead", focus=["GOV"])
Q("AIA.Art6.1", "Article 6(1), 6(2), Annexes I and III", "Classify each AI system against the high-risk criteria",
  "Determine whether each AI system is high-risk, either as a safety component or product under Annex I legislation requiring third-party conformity assessment, or as a use case listed in Annex III (biometrics, critical infrastructure, education, employment, essential services including credit scoring and insurance, law enforcement, migration, administration of justice).",
  ["Classification record per AI system citing Annex I or Annex III point", "Decision tree or procedure for classification", "Review trigger log for changes to intended purpose"],
  roles=["PROV", "DEP"], risk="ALL", maps={"iso42001": "Cl. 6.1.2; Annex A.5.2", "nist": "MAP 1.1, MAP 1.5"},
  note=OMN + " Article 6(1a) to (1c) clarify safety components. Application dates now 2 December 2027 (Annex III) and 2 August 2028 (Annex I).")
Q("AIA.Art6.2", "Article 6(3), 6(4)", "Document any conclusion that an Annex III system is not high-risk",
  "Where an Annex III system is considered not high-risk (narrow procedural task, improving a prior human activity, detecting patterns without replacing human review, or a preparatory task), document the assessment before placing on the market. Systems performing profiling of natural persons are always high-risk. Provide the assessment to authorities on request.",
  ["Written derogation assessment per system with dated approval", "Evidence that the system does not perform profiling", "Copy provided to authority on request, if any"],
  roles=["PROV"], risk="ALL", owner="Legal", maps={"iso42001": "Cl. 6.1.4"},
  note="Registration under Article 49(2) is also required for such systems.")

H(2, "AIA.Art8", "Article 8: Compliance with the requirements")
Q("AIA.Art8.1", "Article 8(1)", "Comply with Section 2 requirements considering state of the art and intended purpose",
  "Ensure the high-risk AI system complies with the Section 2 requirements (Articles 9 to 15), taking into account its intended purpose, the generally acknowledged state of the art and the risk management system.",
  ["Requirements-to-controls traceability matrix for Articles 9 to 15", "Design review records showing state-of-the-art considerations", "Internal compliance assessment report"],
  focus=["GOV", "CONF"], owner="Product Owner", maps={"iso42001": "Cl. 8.1; Annex A.6.2"})

H(2, "AIA.Art9", "Article 9: Risk management system")
ctx(owner="AI Governance Lead", focus=["GOV"])
Q("AIA.Art9.1", "Article 9(1), 9(2)", "Establish a continuous, documented risk management system",
  "Establish, implement, document and maintain a risk management system for the high-risk AI system as a continuous, iterative process across its entire lifecycle with regular systematic review.",
  ["Risk management policy and procedure covering AI lifecycle", "AI risk register with owners, dated reviews", "Risk management plan per high-risk system"],
  maps={"iso42001": "Cl. 6.1.2, 6.1.3, 8.2, 8.3; Annex A.5.2", "nist": "GOVERN 1.3, MAP 1.1, MANAGE 1.1", "iso27001": "Cl. 6.1.2, 8.2"})
Q("AIA.Art9.2", "Article 9(2)(a)", "Identify and analyse known and foreseeable risks",
  "Identify and analyse the known and reasonably foreseeable risks to health, safety or fundamental rights when the system is used as intended.",
  ["Hazard and risk identification workshop output", "Threat model covering AI-specific threats", "Fundamental rights risk screening"],
  focus=["GOV", "CYB", "RIGHTS"], maps={"iso42001": "Cl. 6.1.2; Annex A.5.4", "nist": "MAP 2.3, MAP 3.2, MAP 5.1"})
Q("AIA.Art9.3", "Article 9(2)(b)", "Estimate and evaluate risks including reasonably foreseeable misuse",
  "Estimate and evaluate risks that may emerge under intended use and under conditions of reasonably foreseeable misuse.",
  ["Risk scoring with defined scales", "Misuse case analysis", "Risk acceptance decisions"],
  focus=["GOV", "CYB"], maps={"iso42001": "Cl. 6.1.2", "nist": "MEASURE 1.1, MAP 5.1"})
Q("AIA.Art9.4", "Article 9(2)(c)", "Feed post-market data into risk evaluation",
  "Evaluate other risks that may arise based on data gathered from the post-market monitoring system.",
  ["Post-market monitoring reports linked to risk register updates", "Change log showing risk re-evaluation after incidents or drift"],
  focus=["GOV", "INC"], maps={"iso42001": "Cl. 9.1; Annex A.6.2.6", "nist": "MANAGE 4.1"})
Q("AIA.Art9.5", "Article 9(2)(d), 9(4), 9(5)", "Adopt targeted risk measures and accept only residual risk judged acceptable",
  "Adopt appropriate and targeted risk management measures, considering the combined effect of the Section 2 requirements, so that residual risk per hazard and overall residual risk is judged acceptable. Prefer elimination through design, then mitigation and controls, then information and training for deployers.",
  ["Risk treatment plan with measures and owners", "Residual risk acceptance sign-off by accountable manager", "Information provided to deployers on residual risks"],
  focus=["GOV", "CYB"], maps={"iso42001": "Cl. 6.1.3, 8.3", "nist": "MANAGE 1.2, MANAGE 1.3", "iso27001": "Cl. 6.1.3, 8.3"})
Q("AIA.Art9.6", "Article 9(6) to 9(8)", "Test the system against predefined metrics before market placement",
  "Test the high-risk AI system to identify the most appropriate risk measures and to confirm consistent performance for the intended purpose. Test throughout development and in any event before placing on the market, against predefined metrics and probabilistic thresholds. Testing may include real-world conditions under Article 60.",
  ["Test plan with predefined metrics and thresholds", "Test reports including security and robustness tests", "Release gate checklist showing test sign-off"],
  focus=["GOV", "CYB"], maps={"iso42001": "Annex A.6.2.4, A.6.2.5", "nist": "MEASURE 2.1, MEASURE 2.3, MEASURE 2.5", "iso27001": "A.8.29"})
Q("AIA.Art9.7", "Article 9(9)", "Consider impact on persons under 18 and other vulnerable groups",
  "Consider whether the system is likely to have an adverse impact on persons under 18 and, as appropriate, other vulnerable groups.",
  ["Vulnerable-group impact assessment", "Design decisions responding to identified impacts"],
  focus=["GOV", "RIGHTS"], maps={"iso42001": "Annex A.5.4", "nist": "MAP 1.6, MAP 3.3"})
Q("AIA.Art9.8", "Article 9(10)", "Integrate with existing sector risk management where applicable",
  "Where other Union law requires internal risk management, the Article 9 aspects may be part of or combined with that process (for example for financial institutions).",
  ["Mapping of AI risk process to enterprise risk framework", "Evidence that combined process covers all Article 9 steps"],
  imp="recommended", maps={"iso42001": "Cl. 6.1", "iso27001": "Cl. 6.1"})

H(2, "AIA.Art10", "Article 10: Data and data governance")
ctx(focus=["DATA"], owner="Data Science/ML Lead")
Q("AIA.Art10.1", "Article 10(1), 10(2)", "Apply data governance practices to training, validation and testing data",
  "Subject training, validation and testing data sets to data governance and management practices appropriate to the intended purpose.",
  ["Data governance policy for AI data sets", "Data set register with source, owner and version", "Data management procedure for AI projects"],
  maps={"iso42001": "Annex A.7.2, A.7.3, A.7.4", "nist": "MAP 2.3, MEASURE 2.9", "iso27001": "A.5.9, A.5.12"})
Q("AIA.Art10.2", "Article 10(2)(a) to (c)", "Document design choices, data origin and preparation operations",
  "Cover relevant design choices, data collection processes and origin of data (and for personal data, the original purpose of collection), and data preparation operations such as annotation, labelling, cleaning, enrichment and aggregation.",
  ["Data provenance records and lineage diagram", "Original collection purpose record for personal data", "Data preparation procedure and labelling guidelines"],
  focus=["DATA", "PRIV", "DOC"], maps={"iso42001": "Annex A.7.5, A.7.6", "gdpr": "Art. 5(1)(b), 6(4), 30", "nist": "MAP 2.3"})
Q("AIA.Art10.3", "Article 10(2)(d), 10(2)(e)", "State data assumptions and assess data availability and suitability",
  "Formulate assumptions about what the data measure and represent, and assess the availability, quantity and suitability of the data sets needed.",
  ["Data requirements specification", "Data suitability assessment"],
  maps={"iso42001": "Annex A.7.4", "nist": "MAP 2.3"})
Q("AIA.Art10.4", "Article 10(2)(f), 10(2)(g)", "Examine and mitigate bias",
  "Examine data sets for possible biases likely to affect health and safety, impact fundamental rights or lead to prohibited discrimination, particularly where outputs influence future inputs, and adopt measures to detect, prevent and mitigate those biases.",
  ["Bias examination report with metrics", "Mitigation actions and re-test results", "Feedback-loop analysis for continuously learning systems"],
  focus=["DATA", "RIGHTS"], maps={"iso42001": "Annex A.7.4, A.5.4", "nist": "MEASURE 2.11, MAP 2.3"})
Q("AIA.Art10.5", "Article 10(2)(h)", "Identify data gaps that prevent compliance",
  "Identify relevant data gaps or shortcomings that prevent compliance with the Act and how they can be addressed.",
  ["Data gap register with remediation plan"],
  maps={"iso42001": "Annex A.7.4"})
Q("AIA.Art10.6", "Article 10(3), 10(4)", "Ensure data sets are relevant, representative and suited to the deployment setting",
  "Ensure data sets are relevant, sufficiently representative and, to the best extent possible, error-free and complete for the intended purpose, with appropriate statistical properties, and reflect the geographical, contextual, behavioural or functional setting of use.",
  ["Data quality report (completeness, error rate, representativeness)", "Statistical property analysis for affected groups", "Setting-specific data coverage assessment"],
  maps={"iso42001": "Annex A.7.4", "nist": "MEASURE 2.9, MAP 2.3"})
Q("AIA.Art10.7", "Article 10(6)", "Apply data requirements to test data for non-training systems",
  "For high-risk systems not trained on data, apply the data governance and quality requirements to testing data sets.",
  ["Testing data set governance record"], imp="mandatory", maps={"iso42001": "Annex A.7.4"},
  note=OMN + " Former Article 10(5) on special-category data for bias detection was deleted and moved to Article 4a.")
Q("AIA.Art10.8", "Article 10(1), Article 4a(1)", "Protect personal data in AI data sets",
  "Where training, validation or testing data contain personal data, meet the GDPR principles (lawfulness, purpose limitation, minimisation, accuracy, storage limitation, security) and run a DPIA where required. Apply the Article 4a conditions to any special-category data used for bias detection.",
  ["DPIA for AI training and testing data", "Lawful basis and purpose compatibility assessment", "Data minimisation and retention rules for AI data sets", "Record of processing activities entry"],
  focus=["PRIV", "DATA"], owner="DPO", maps={"gdpr": "Art. 5, 6, 9, 25, 30, 35", "iso27001": "A.5.34, A.8.11, A.8.10", "iso42001": "Annex A.7.2, A.7.4"},
  note="Interpretation needed: this row links Article 10 to GDPR duties that apply through Article 2(7). It is a practical control, not a separate AI Act obligation.")
Q("AIA.Art10.9", "Article 10(2), Article 15(5)", "Protect AI data sets against poisoning and unauthorised change",
  "Protect training, validation and testing data against manipulation (data poisoning), unauthorised access and tampering, consistent with the cybersecurity expectations in Article 15.",
  ["Data integrity controls (hashing, versioning, signed data sets)", "Access control review for data stores and pipelines", "Data poisoning threat assessment and detection results"],
  focus=["CYB", "DATA"], owner="CISO", maps={"iso27001": "A.5.15, A.8.3, A.8.24, A.8.32", "iso42001": "Annex A.7.2", "nist": "MEASURE 2.7"},
  note="Interpretation needed: derived from Article 10 combined with Article 15(5), which names data poisoning.")

H(2, "AIA.Art11", "Article 11: Technical documentation")
ctx(focus=["DOC"], owner="Quality Manager")
Q("AIA.Art11.1", "Article 11(1), Annex IV", "Draw up and maintain technical documentation before market placement",
  "Draw up technical documentation before placing the system on the market or putting it into service, keep it up to date, and include at least the Annex IV elements. SMEs and small mid-caps may use the Commission's simplified form.",
  ["Technical documentation file with Annex IV table of contents mapping", "Document version history and review log", "Simplified form, if applicable"],
  maps={"iso42001": "Cl. 7.5; Annex A.6.2.7", "nist": "GOVERN 1.4, MAP 4.1"},
  note=OMN + " Simplified form extended to small mid-cap enterprises.")
Q("AIA.Art11.2", "Article 11(1), Annex IV point 2(h)", "Document cybersecurity measures in the technical documentation",
  "Include in the technical documentation the cybersecurity measures assessed and implemented, within the Annex IV description of validation and testing.",
  ["Cybersecurity design description and test summary", "Penetration test and AI red-team summary"],
  focus=["CYB", "DOC"], owner="CISO", maps={"iso27001": "A.8.29", "iso42001": "Annex A.6.2.4"})
Q("AIA.Art11.3", "Article 11(2)", "Use a single documentation set for product-embedded systems",
  "For high-risk AI systems related to products under Annex I Section A legislation, draw up a single technical documentation set combining AI Act and sector requirements.",
  ["Combined technical file mapped to both regimes"], roles=["PROV"], imp="mandatory", applies="2028-08-02 (Annex I systems)",
  maps={"iso42001": "Cl. 7.5"})

H(2, "AIA.Art12", "Article 12: Record-keeping (logging)")
ctx(focus=["CYB", "DOC"], owner="Product Owner")
Q("AIA.Art12.1", "Article 12(1)", "Enable automatic event logging over the system lifetime",
  "Design the high-risk AI system so that it technically allows automatic recording of events (logs) over its lifetime.",
  ["Logging design specification", "Sample log extracts showing events recorded", "Logging configuration for production"],
  maps={"iso27001": "A.8.15", "iso42001": "Annex A.6.2.8", "nist": "MEASURE 2.8, GOVERN 1.4"})
Q("AIA.Art12.2", "Article 12(2)", "Log events relevant to risk, post-market monitoring and operation monitoring",
  "Ensure logging enables traceability appropriate to the intended purpose, covering events relevant to identifying risk or substantial modification, supporting post-market monitoring, and supporting deployer monitoring under Article 26(5).",
  ["Logged-event catalogue mapped to the three purposes", "Log review procedure"],
  maps={"iso27001": "A.8.15, A.8.16", "iso42001": "Annex A.6.2.8"})
Q("AIA.Art12.3", "Article 12(3)", "Log minimum data for remote biometric identification systems",
  "For remote biometric identification systems under Annex III point 1(a), log at minimum the period of each use, the reference database checked, input data that produced a match, and the persons who verified results.",
  ["Log schema showing the four mandatory fields", "Sample logs"], risk="HIGH", focus=["CYB", "PRIV", "DOC"],
  maps={"gdpr": "Art. 5(1)(c), 32", "iso27001": "A.8.15"})
Q("AIA.Art12.4", "Article 12, Article 19, Article 26(6)", "Protect logs from tampering and limit exposure of personal data in logs",
  "Protect automatically generated logs against unauthorised access, alteration and deletion, and minimise personal data they contain, while keeping them for the required period.",
  ["Log integrity controls (write-once storage, hashing, SIEM forwarding)", "Access control to log stores", "Log privacy review and retention schedule"],
  focus=["CYB", "PRIV"], owner="CISO", maps={"iso27001": "A.8.15, A.5.33", "gdpr": "Art. 5(1)(c), 5(1)(e), 32"},
  note="Interpretation needed: derived from Articles 12, 19 and 26(6) combined with GDPR minimisation and security duties.")

H(2, "AIA.Art13", "Article 13: Transparency and information to deployers")
ctx(focus=["TRANS", "DOC"], owner="Product Owner")
Q("AIA.Art13.1", "Article 13(1)", "Design for sufficient transparency so deployers can interpret outputs",
  "Design and develop the system so its operation is sufficiently transparent for deployers to interpret output and use it appropriately.",
  ["Explainability design notes", "Deployer usability or interpretability test results"],
  maps={"iso42001": "Annex A.8.2", "nist": "MEASURE 2.9, GOVERN 4.2"})
Q("AIA.Art13.2", "Article 13(2), 13(3)(a), 13(3)(b)(i)", "Provide clear instructions for use with provider details and intended purpose",
  "Provide instructions for use in an appropriate digital format that include concise, complete, correct and clear information, including provider identity and contact details and the intended purpose.",
  ["Published instructions for use with version and date", "Document review record by Legal and Product"],
  maps={"iso42001": "Annex A.8.2"})
Q("AIA.Art13.3", "Article 13(3)(b)(ii)", "State accuracy, robustness and cybersecurity levels in the instructions",
  "Include the level of accuracy and its metrics, robustness and cybersecurity against which the system was tested and validated, and known circumstances that may affect those levels.",
  ["Instructions section on accuracy, robustness and cybersecurity", "Test reports supporting the declared levels"],
  focus=["CYB", "TRANS"], owner="CISO", maps={"iso27001": "A.5.37", "iso42001": "Annex A.8.2", "nist": "MEASURE 2.5, 2.7"})
Q("AIA.Art13.4", "Article 13(3)(b)(iii) to (vii)", "Disclose foreseeable risks, explainability, group performance and data specifications",
  "Include known or foreseeable risks to health, safety or fundamental rights, explainability capabilities, performance for specific groups, input data specifications and information to interpret output.",
  ["Instructions section on limitations and risks", "Group performance analysis"],
  maps={"iso42001": "Annex A.8.2", "nist": "MAP 3.2, MEASURE 2.11"})
Q("AIA.Art13.5", "Article 13(3)(c) to (f)", "Describe pre-determined changes, oversight measures, resources, maintenance and log mechanisms",
  "Include pre-determined changes assessed at conformity assessment, human oversight measures, computational and hardware needs, expected lifetime and maintenance (including software updates), and mechanisms for deployers to collect, store and interpret logs.",
  ["Instructions sections covering each item", "Maintenance and patch policy communicated to deployers"],
  focus=["TRANS", "CYB"], maps={"iso42001": "Annex A.8.2", "iso27001": "A.8.8"})

H(2, "AIA.Art14", "Article 14: Human oversight")
ctx(focus=["TRANS"], owner="Product Owner")
Q("AIA.Art14.1", "Article 14(1) to 14(3)", "Design the system for effective human oversight proportionate to risk",
  "Design and develop the system, with appropriate human-machine interface tools, so natural persons can effectively oversee it while in use, aiming to prevent or minimise risks to health, safety or fundamental rights. Oversight measures must be proportionate to risk, autonomy and context.",
  ["Human oversight design specification", "Interface walkthrough or usability test results", "Oversight measures list split into built-in and deployer-implemented"],
  maps={"iso42001": "Annex A.9.2, A.6.2.3", "nist": "GOVERN 3.2, MAP 3.5"})
Q("AIA.Art14.2", "Article 14(4)(a) to (c)", "Enable overseers to understand limitations, avoid automation bias and interpret outputs",
  "Enable overseers to understand the system's capacities and limitations, monitor operation and detect anomalies, stay aware of automation bias, and correctly interpret output.",
  ["Overseer training content", "Interface features showing confidence or explanation", "Anomaly detection and alerting configuration"],
  maps={"iso42001": "Annex A.9.2", "nist": "MEASURE 3.3, MAP 3.5"})
Q("AIA.Art14.3", "Article 14(4)(d), 14(4)(e)", "Provide override, disregard and stop capability",
  "Enable overseers to decide not to use the system or to disregard, override or reverse output, and to intervene or stop the system in a safe state (a stop button or similar).",
  ["Override and stop function test evidence", "Safe-state design description", "Runbook for interrupting the system"],
  focus=["TRANS", "CYB"], maps={"iso42001": "Annex A.9.2", "nist": "MANAGE 2.4"})
Q("AIA.Art14.4", "Article 14(5)", "Require dual verification for remote biometric identification",
  "For Annex III point 1(a) systems, ensure no action or decision is taken on an identification unless separately verified and confirmed by at least two competent natural persons, subject to the law-enforcement and migration exception.",
  ["Dual verification workflow and audit trail", "Authority and competence records of verifiers"], focus=["TRANS", "RIGHTS"],
  maps={"iso42001": "Annex A.9.2"})

H(2, "AIA.Art15", "Article 15: Accuracy, robustness and cybersecurity")
ctx(focus=["CYB"], owner="CISO")
Q("AIA.Art15.1", "Article 15(1)", "Achieve and maintain appropriate accuracy, robustness and cybersecurity across the lifecycle",
  "Design and develop the system to achieve an appropriate level of accuracy, robustness and cybersecurity and to perform consistently in those respects throughout its lifecycle.",
  ["Security and robustness requirements specification", "Lifecycle monitoring dashboard for accuracy and security KPIs", "Periodic re-validation reports"],
  maps={"iso27001": "A.5.8, A.8.25", "iso42001": "Annex A.6.2.2, A.6.2.4", "nist": "MEASURE 2.5, MEASURE 2.7, MEASURE 2.6"})
Q("AIA.Art15.2", "Article 15(3)", "Declare accuracy levels and metrics in the instructions of use",
  "Declare the levels of accuracy and relevant accuracy metrics in the accompanying instructions of use.",
  ["Instructions of use with accuracy metrics", "Evaluation report supporting the declared values"],
  focus=["TRANS", "CYB"], owner="Data Science/ML Lead", maps={"iso42001": "Annex A.8.2", "nist": "MEASURE 2.5"})
Q("AIA.Art15.3", "Article 15(4)", "Build resilience to errors, faults and inconsistencies",
  "Make the system as resilient as possible to errors, faults or inconsistencies in the system or its environment, particularly through interaction with persons or other systems, using technical and organisational measures such as redundancy, backup or fail-safe plans.",
  ["Fault tolerance and fail-safe design documents", "Backup and recovery test results for the AI system", "Chaos or fault-injection test reports"],
  maps={"iso27001": "A.8.13, A.8.14, A.5.30", "iso42001": "Annex A.6.2.4", "nist": "MEASURE 2.6, MANAGE 2.4"})
Q("AIA.Art15.4", "Article 15(4)", "Mitigate feedback loops in continuously learning systems",
  "For systems that keep learning after market placement, eliminate or reduce as far as possible the risk of biased outputs influencing future inputs, and apply mitigation.",
  ["Feedback-loop risk analysis", "Drift and bias monitoring configuration", "Retraining control and approval procedure"],
  focus=["CYB", "DATA", "RIGHTS"], owner="Data Science/ML Lead", maps={"iso42001": "Annex A.6.2.6", "nist": "MEASURE 2.11, MANAGE 4.1"})
Q("AIA.Art15.5", "Article 15(5), first and second subparagraphs", "Resist unauthorised third-party attempts to alter use, outputs or performance",
  "Make the system resilient against attempts by unauthorised third parties to alter its use, outputs or performance by exploiting vulnerabilities, with technical solutions appropriate to the circumstances and risks.",
  ["Threat model and security architecture for the AI system", "Penetration test report covering the AI system and its APIs", "Vulnerability management records for AI components and dependencies", "Access control and authentication configuration"],
  maps={"iso27001": "A.5.15, A.8.2, A.8.5, A.8.8, A.8.9, A.8.25, A.8.28, A.8.29", "iso42001": "Annex A.6.2.4", "nist": "MEASURE 2.7, MANAGE 2.3"})
Q("AIA.Art15.6", "Article 15(5), third subparagraph", "Protect against data and model poisoning",
  "Where appropriate, include measures to prevent, detect, respond to, resolve and control attacks that manipulate the training data set (data poisoning) or pre-trained components used in training (model poisoning).",
  ["Training pipeline integrity controls", "Pre-trained component provenance and scanning records", "Poisoning detection test results"],
  maps={"iso27001": "A.5.21, A.8.28, A.8.32", "iso42001": "Annex A.7.2, A.10.3", "nist": "MEASURE 2.7"})
Q("AIA.Art15.7", "Article 15(5), third subparagraph", "Protect against adversarial examples and model evasion",
  "Where appropriate, include measures against inputs designed to cause the model to make a mistake (adversarial examples or model evasion).",
  ["Adversarial robustness test results", "Input validation and anomaly filtering configuration", "AI red-team report"],
  maps={"iso27001": "A.8.29", "iso42001": "Annex A.6.2.4", "nist": "MEASURE 2.7"})
Q("AIA.Art15.8", "Article 15(5), third subparagraph", "Protect against confidentiality attacks and model flaws",
  "Where appropriate, include measures against confidentiality attacks (for example model extraction, inversion or membership inference) and model flaws.",
  ["Model access and rate-limiting controls", "Privacy attack testing results (membership inference, inversion)", "Model hardening and secure storage records"],
  focus=["CYB", "PRIV"], maps={"iso27001": "A.8.3, A.8.24, A.8.12", "iso42001": "Annex A.6.2.4", "nist": "MEASURE 2.7, MEASURE 2.10", "gdpr": "Art. 32"})
Q("AIA.Art15.9", "Article 42(2), Article 42(3)", "Use cybersecurity certification or CRA compliance for presumption of conformity",
  "Where available, rely on a cybersecurity scheme certificate under Regulation (EU) 2019/881, or compliance with Regulation (EU) 2024/2847 (Cyber Resilience Act), to be presumed to comply with Article 15 cybersecurity requirements to the extent covered.",
  ["Certificate or statement of conformity and scope mapping to Article 15", "CRA conformity documentation, if applicable"],
  imp="recommended", focus=["CYB", "CONF"], owner="CISO", maps={"iso27001": "Cl. 4.4"},
  note=OMN + " Article 42(3) added the Cyber Resilience Act presumption.")
