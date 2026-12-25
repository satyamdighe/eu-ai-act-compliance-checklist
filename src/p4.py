from core import *

OMN = "Amended by Regulation (EU) 2026/1744 (Digital Omnibus on AI)."
S5 = "Chapter III Section 5 is not named in the amended Article 113(c) date. Formal date is 2026-08-02, but the obligation operates only for high-risk systems. Interpretation needed: confirm the effective date with counsel."

# ---------------- Conformity, declaration, CE, registration ----------------
H(2, "AIA.Art43-49", "Articles 43 to 49: Conformity assessment, declaration, marking and registration")
ctx(risk="HIGH", applies="2026-08-02 (formal); operative with high-risk obligations, see annotation", roles=["PROV"], owner="Compliance", focus=["CONF"])
Q("AIA.Art43.1", "Article 43(1), 43(2), Annexes VI and VII", "Select and complete the correct conformity assessment procedure",
  "For Annex III point 1 (biometrics), choose internal control (Annex VI) or notified body assessment (Annex VII), and use Annex VII where harmonised standards or common specifications do not exist or were not fully applied. For Annex III points 2 to 8, follow internal control under Annex VI.",
  ["Conformity assessment procedure selection record", "Annex VI internal control file or Annex VII notified body assessment", "Standards applicability statement"], note=S5)
Q("AIA.Art43.2", "Article 43(3)", "Follow the sector conformity procedure for Annex I products",
  "For high-risk systems covered by Annex I Section A legislation, follow the conformity assessment procedure under that legislation, with Section 2 requirements and QMS assessment included.",
  ["Integrated conformity assessment file", "Notified body certificate covering AI requirements"], applies="2028-08-02 (Annex I systems)",
  note=OMN + " Article 43(3) was replaced and clarified.")
Q("AIA.Art43.3", "Article 43(4)", "Repeat conformity assessment after a substantial modification",
  "Undergo a new conformity assessment where a substantial modification occurs. For continuously learning systems, changes pre-determined at the initial assessment and documented in the technical documentation are not a substantial modification.",
  ["Substantial modification criteria and assessment procedure", "Change log showing modification decisions", "Documented pre-determined changes", "Repeat conformity assessment record"], focus=["CONF", "GOV"], note=S5)
Q("AIA.Art47.1", "Article 47(1), 47(2), 47(4)", "Draw up and keep the EU declaration of conformity for 10 years",
  "Draw up a written, machine-readable, physical or electronically signed EU declaration of conformity per system with the Annex V content, translated for the Member States concerned, keep it for 10 years, keep it up to date and supply a copy on request. By signing, the provider assumes responsibility for compliance.",
  ["Signed EU declaration of conformity with Annex V content", "Translations", "Retention record"], focus=["CONF", "DOC"], note=S5)
Q("AIA.Art48.1", "Article 48(1) to 48(5)", "Affix CE marking visibly, legibly and indelibly (digital where provided digitally)",
  "Affix the CE marking following Article 30 of Regulation (EC) 765/2008. Use a digital CE marking for digitally provided systems, accessible via the interface or a machine-readable code, and add the notified body number where applicable.",
  ["CE marking evidence", "Notified body identification number display"], note=S5)
Q("AIA.Art49.1", "Article 49(1), 49(4), 49(5)", "Register Annex III systems in the EU database before market placement",
  "Before placing on the market or putting into service an Annex III high-risk system (except point 2, critical infrastructure, which is registered nationally), register the provider and system in the EU database. Law enforcement, migration, asylum and border control uses are registered in a secure non-public section.",
  ["EU database registration record", "Annex VIII information checklist"], note=S5)
Q("AIA.Art49.2", "Article 6(4), Article 49(2)", "Register Annex III systems judged not high-risk",
  "A provider that concluded an Annex III system is not high-risk under Article 6(3) still registers itself and the system in the EU database before placing it on the market.",
  ["Registration record", "Article 6(3) assessment reference"], risk="ALL", note=S5 + " Annex VIII Section B points 7 and 9 were deleted by Regulation (EU) 2026/1744.")

# ---------------- Chapter IV Transparency ----------------
H(1, "AIA.CH4", "Chapter IV: Transparency obligations for certain AI systems")
H(2, "AIA.Art50", "Article 50: Transparency obligations")
ctx(risk="LIMITED", applies=D_2026_08, roles=["PROV-ANY"], owner="Product Owner", focus=["TRANS"])
Q("AIA.Art50.1", "Article 50(1), 50(5)", "Inform people they are interacting with an AI system",
  "Design AI systems that interact directly with natural persons so that persons are informed they are interacting with AI, unless obvious to a reasonably well-informed person. Provide the information clearly at the latest at first interaction, in an accessible way. Systems authorised by law to detect, prevent, investigate or prosecute criminal offences are excepted subject to statutory safeguards, unless available to the public to report a criminal offence.",
  ["Screenshots of AI disclosure in chatbot, voice and agent flows", "Design standard for AI interaction notice", "Accessibility review of the notice"], maps={"iso42001": "Annex A.8.2, A.8.5", "nist": "GOVERN 4.2"})
Q("AIA.Art50.2", "Article 50(2), 50(5)", "Mark synthetic audio, image, video and text outputs in a machine-readable format",
  "Providers of AI systems, including general-purpose AI systems, that generate synthetic audio, image, video or text ensure outputs are marked in a machine-readable format and detectable as artificially generated or manipulated, using effective, interoperable, robust and reliable technical solutions as far as technically feasible.",
  ["Watermarking or provenance metadata implementation (for example C2PA or equivalent)", "Detection and robustness test results", "Adherence to relevant code of practice, if used"], focus=["TRANS", "CYB"],
  note=OMN + " Systems placed on the market before 2 August 2026 must comply by 2 December 2026 (new Article 111(4)).", maps={"iso27001": "A.8.24"})
Q("AIA.Art50.3", "Article 50(3), 50(5)", "Inform people exposed to emotion recognition or biometric categorisation",
  "Deployers of emotion recognition or biometric categorisation systems inform exposed persons of the operation of the system and process personal data in accordance with GDPR, EUDPR and the Law Enforcement Directive.",
  ["Notice to exposed persons", "Lawful basis and DPIA record", "Signage or on-screen notice evidence"], roles=["DEP-ANY"], focus=["TRANS", "PRIV"], owner="DPO", maps={"gdpr": "Art. 6, 9, 13, 35"})
Q("AIA.Art50.4", "Article 50(4), 50(5)", "Disclose deep fakes and public-interest AI-generated text",
  "Deployers of AI generating or manipulating image, audio or video that constitutes a deep fake disclose that it is artificially generated or manipulated (limited disclosure for evidently artistic or satirical works). Deployers publishing AI-generated text to inform the public on matters of public interest disclose it, unless the text has undergone human review or editorial control and a natural or legal person holds editorial responsibility; the statutory criminal-law exception also applies.",
  ["Content labelling procedure", "Examples of labelled content", "Editorial review procedure and responsible person"], roles=["DEP-ANY"], owner="Compliance")
Q("AIA.Art50.5", "Article 50(6)", "Keep Article 50 duties alongside high-risk obligations",
  "Article 50 transparency does not displace Chapter III obligations or other transparency duties under Union or national law.",
  ["Combined transparency obligations register"], roles=["ANY"], imp="recommended", owner="Compliance")

# ---------------- Chapter V GPAI ----------------
H(1, "AIA.CH5", "Chapter V: General-purpose AI models")
H(2, "AIA.Art51-52", "Articles 51 and 52: Classification of GPAI models with systemic risk")
ctx(risk="GPAI", applies=D_2025_08, roles=["GPAI"], owner="Legal", focus=["GOV", "CONF"])
Q("AIA.Art51.1", "Article 51(1), 51(2)", "Assess whether the model has high-impact capabilities (10^25 FLOP presumption)",
  "Assess whether the general-purpose AI model has high-impact capabilities. It is presumed to have them where cumulative training compute exceeds 10^25 floating point operations.",
  ["Training compute record", "Systemic risk classification assessment", "Capability evaluation results"], maps={"iso42001": "Cl. 6.1.2", "nist": "MAP 1.1"})
Q("AIA.Art52.1", "Article 52(1), 52(2)", "Notify the Commission within two weeks of meeting the systemic-risk threshold",
  "Notify the Commission without delay and in any event within two weeks after the threshold is met or it becomes known it will be met, with supporting information. The provider may present substantiated arguments that the model nonetheless does not present systemic risk.",
  ["Notification to the Commission with date", "Substantiated arguments file, if used"], roles=["GPAI-SR"], risk="GPAI-SR", focus=["CONF"])

H(2, "AIA.Art53", "Article 53: Obligations of providers of general-purpose AI models")
ctx(risk="GPAI", applies=D_2025_08, roles=["GPAI"], owner="Compliance", focus=["DOC", "CONF"])
Q("AIA.Art53.1", "Article 53(1)(a), Annex XI", "Maintain model technical documentation for the AI Office and authorities",
  "Draw up and keep up to date the technical documentation of the model, including training and testing process and evaluation results, with at least the Annex XI content, available on request.",
  ["Model technical documentation (Annex XI mapping)", "Version history", "Evaluation reports"], maps={"iso42001": "Annex A.6.2.7", "nist": "GOVERN 1.4"},
  note="Article 53(2) exempts qualifying free and open-source models from points (a) and (b), except models with systemic risk.")
Q("AIA.Art53.2", "Article 53(1)(b), Annex XII", "Provide information to downstream AI system providers",
  "Draw up, keep up to date and make available information and documentation to providers integrating the model, enabling them to understand capabilities and limitations and to comply with the Act, with at least the Annex XII content. The Article 53(2) exception applies only to qualifying free and open-source models without systemic risk.",
  ["Downstream provider information pack (Annex XII mapping)", "Distribution and access log", "Confidentiality arrangements"], focus=["TRANS", "SUPPLY"], maps={"iso42001": "Annex A.8.2, A.10.4"})
Q("AIA.Art53.3", "Article 53(1)(c)", "Operate a copyright compliance policy including text and data mining opt-outs",
  "Put in place a policy to comply with Union copyright law, in particular to identify and comply with rights reservations expressed under Article 4(3) of Directive (EU) 2019/790.",
  ["Copyright compliance policy", "Crawler and opt-out detection and compliance procedure", "Complaint handling record"], focus=["GOV", "DATA"], owner="Legal")
Q("AIA.Art53.4", "Article 53(1)(d)", "Publish a sufficiently detailed training content summary using the AI Office template",
  "Draw up and make publicly available a sufficiently detailed summary of the content used for training the model, following the AI Office template.",
  ["Published training content summary", "Template mapping and review record"], focus=["TRANS", "DATA"],
  note="Personal data used in training remains subject to the GDPR. Cross-check with the DPO.")
Q("AIA.Art53.5", "Article 53(3), 53(4)", "Cooperate with authorities and demonstrate compliance through a code of practice, standard or alternative means",
  "Cooperate with the Commission and national authorities. Rely on codes of practice (until harmonised standards exist) or demonstrate alternative adequate means of compliance for Commission assessment.",
  ["Code of practice adherence statement", "Alternative means of compliance assessment, if applicable"], focus=["CONF"], maps={"iso42001": "Cl. 9.2"})
Q("AIA.Art54.1", "Article 54", "Appoint an EU authorised representative (third-country GPAI providers)",
  "Providers established in third countries appoint, before placing a GPAI model on the Union market, an EU-established authorised representative by written mandate that verifies documentation, retains documents for 10 years and cooperates with the AI Office. Qualifying free and open-source models without systemic risk are exempt under Article 54(6).",
  ["Signed mandate", "Representative task checklist"], roles=["GPAI", "AREP"], focus=["CONF"])

H(2, "AIA.Art55", "Article 55: Obligations for GPAI models with systemic risk")
ctx(risk="GPAI-SR", applies=D_2025_08, roles=["GPAI-SR"], owner="CISO", focus=["CYB", "GOV"])
Q("AIA.Art55.1", "Article 55(1)(a)", "Evaluate the model and conduct documented adversarial testing",
  "Perform model evaluation using standardised protocols and tools reflecting the state of the art, including conducting and documenting adversarial testing to identify and mitigate systemic risks.",
  ["Model evaluation reports", "Adversarial testing and red-team reports with findings and fixes", "Evaluation protocol references"], maps={"iso27001": "A.8.29", "iso42001": "Annex A.6.2.4", "nist": "MEASURE 2.7, MEASURE 1.1"})
Q("AIA.Art55.2", "Article 55(1)(b)", "Assess and mitigate systemic risks at Union level",
  "Assess and mitigate possible systemic risks at Union level, including their sources, arising from development, placing on the market or use of the model.",
  ["Systemic risk assessment", "Mitigation plan with owners", "Risk review minutes"], focus=["GOV"], maps={"iso42001": "Cl. 6.1.2, 6.1.3", "nist": "MAP 5.1, MANAGE 1.2"})
Q("AIA.Art55.3", "Article 55(1)(c)", "Track, document and report serious incidents to the AI Office without undue delay",
  "Keep track of, document and report without undue delay to the AI Office and, as appropriate, national authorities relevant information about serious incidents and possible corrective measures.",
  ["Serious incident register", "AI Office report copies", "Corrective measures log"], focus=["INC"], maps={"iso27001": "A.5.24, A.5.25, A.5.26, A.5.27", "iso42001": "Annex A.8.3, A.8.4", "nist": "MANAGE 4.3"})
Q("AIA.Art55.4", "Article 55(1)(d)", "Ensure adequate cybersecurity for the model and its physical infrastructure",
  "Ensure an adequate level of cybersecurity protection for the general-purpose AI model with systemic risk and the physical infrastructure of the model.",
  ["Model weights protection controls (access, encryption, segregation)", "Physical and environmental security of training and hosting infrastructure", "Security assessment or penetration test of model infrastructure", "Insider-threat and privileged access controls"], focus=["CYB"],
  maps={"iso27001": "A.5.15, A.7.1 to A.7.5, A.8.2, A.8.3, A.8.20, A.8.24", "iso42001": "Annex A.6.2.4", "nist": "MEASURE 2.7"})
Q("AIA.Art55.5", "Article 55(2)", "Demonstrate compliance through an approved code of practice, harmonised standard or alternative means",
  "Rely on a code of practice (until harmonised standards are published) or demonstrate alternative adequate means of compliance for Commission assessment. Compliance with harmonised standards gives a presumption of conformity.",
  ["Code of practice adherence statement", "Gap analysis against the code of practice"], focus=["CONF"], owner="Compliance",
  note=OMN + " Article 56(6) was amended on how the Commission assesses the adequacy of codes of practice.")

# ---------------- Chapter VI (selected) ----------------
H(1, "AIA.CH6", "Chapter VI: Sandboxes and real-world testing (selected)")
H(2, "AIA.Art59-61", "Articles 59 to 61: Personal data in sandboxes and real-world testing")
ctx(risk="HIGH", applies="2026-08-02 (general application); sandboxes operational by 2027-08-02", roles=["PROV"], owner="DPO", focus=["PRIV"])
Q("AIA.Art59.1", "Article 59(1)", "Meet all conditions before reusing personal data in an AI regulatory sandbox",
  "Process personal data lawfully collected for other purposes in the sandbox only for developing, training and testing certain AI systems in the substantial public interest and where all Article 59(1) conditions are met: necessity, risk monitoring, isolated and protected environment, no onward sharing, no effect on data subject rights, technical and organisational protection, deletion, logging and documentation.",
  ["Sandbox plan and data protection conditions checklist", "DPIA and data protection authority involvement record", "Isolated processing environment configuration", "Deletion and logging evidence"], focus=["PRIV", "CYB"], imp="mandatory", maps={"gdpr": "Art. 6(4), 35, 89", "iso27001": "A.8.31, A.8.33"},
  note="Applies only to providers participating in a sandbox. National sandboxes must be operational by 2 August 2027 under amended Article 57.")
Q("AIA.Art60.1", "Article 60(4)", "Meet all conditions before testing in real-world conditions",
  "Before real-world testing outside sandboxes, have a testing plan approved by the market surveillance authority, register the test, be established or represented in the Union, safeguard transfers of data to third countries, limit duration to six months (extendable once), protect vulnerable subjects, have deployer agreements, obtain informed consent, provide qualified oversight and be able to reverse or disregard outputs.",
  ["Real-world testing plan and authority approval", "Test registration identifier", "Deployer agreement", "Reversal and disregard procedure"], focus=["GOV", "CONF", "PRIV"], imp="mandatory", owner="Legal", maps={"gdpr": "Art. 6, 7, 13"},
  note=OMN + " Article 60 extended to Annex I Section A systems. New Article 60a covers Annex I Section B products.")
Q("AIA.Art61.1", "Article 61, Article 60(5)", "Obtain freely given informed consent and honour withdrawal and deletion requests",
  "Obtain freely given informed consent from test subjects before participation, with the required information, and allow withdrawal and immediate deletion of personal data at any time without detriment.",
  ["Consent form with required information", "Consent register", "Withdrawal and deletion request log"], focus=["PRIV", "RIGHTS"], imp="mandatory", maps={"gdpr": "Art. 7, 17"})
Q("AIA.Art60.2", "Article 60(7), 60(8)", "Report serious incidents during testing and notify suspension or termination",
  "Report any serious incident during real-world testing under Article 73, adopt immediate mitigation or suspend or terminate testing, have a prompt recall procedure, and notify suspension, termination and final outcomes to the national authority.",
  ["Incident report copies", "Recall procedure", "Notification of suspension or outcome"], focus=["INC", "CONF"], imp="mandatory", owner="Compliance")

# ---------------- Chapter IX ----------------
H(1, "AIA.CH9", "Chapter IX: Post-market monitoring, information sharing and market surveillance")
H(2, "AIA.Art72", "Article 72: Post-market monitoring")
ctx(risk="HIGH", applies="2026-08-02 (formal); operative with high-risk obligations, see annotation", roles=["PROV"], owner="Product Owner", focus=["INC", "GOV"])
CH9 = "Chapter IX is not named in the amended Article 113(c) date. Formal date is 2026-08-02, but the obligation operates only for high-risk systems. Interpretation needed: confirm the effective date with counsel."
Q("AIA.Art72.1", "Article 72(1), 72(2)", "Establish a documented post-market monitoring system",
  "Establish and document a post-market monitoring system proportionate to the AI technology and risks, which actively and systematically collects, documents and analyses data on performance throughout the lifetime to evaluate continuous compliance with Chapter III Section 2, including interaction with other AI systems.",
  ["Post-market monitoring procedure", "Data collection design (telemetry, deployer feedback, complaints)", "Periodic monitoring reports"], maps={"iso42001": "Cl. 9.1; Annex A.6.2.6", "nist": "MANAGE 4.1, MEASURE 3.1", "iso27001": "A.8.16"}, note=CH9)
Q("AIA.Art72.2", "Article 72(3)", "Base monitoring on a plan included in the technical documentation",
  "Base the system on a post-market monitoring plan that forms part of the Annex IV technical documentation. The Commission will adopt guidance and a template by 2 September 2027.",
  ["Post-market monitoring plan", "Plan mapped to Commission template when published"], focus=["DOC", "INC"], owner="Quality Manager", note=CH9 + " " + OMN + " The template is now due as Commission guidance by 2 September 2027 (previously an implementing act by 2 February 2026).")
Q("AIA.Art72.3", "Article 72(4)", "Integrate with existing sector monitoring where available",
  "Providers of Annex I Section A products, and financial institutions placing Annex III point 5 systems on the market, may integrate AI Act monitoring into existing systems if an equivalent level of protection is achieved.",
  ["Integration mapping to sector monitoring system"], imp="recommended", note=CH9)
Q("AIA.Art72.4", "Article 72(1), 72(2), Article 15(1)", "Monitor security events and degradation of the AI system in production",
  "Include security-relevant telemetry (attacks, anomalous inputs, model drift, accuracy degradation) in post-market monitoring so continuing compliance with accuracy, robustness and cybersecurity requirements can be evaluated.",
  ["SIEM or monitoring use cases for the AI system", "Drift and performance monitoring dashboard", "Security event review records"], focus=["CYB", "INC"], owner="CISO", maps={"iso27001": "A.8.15, A.8.16", "nist": "MEASURE 2.4, MANAGE 4.1"},
  note=CH9 + " Interpretation needed: practical control linking Article 72 to Article 15.")

H(2, "AIA.Art73", "Article 73: Reporting of serious incidents")
ctx(owner="CISO", focus=["INC", "CYB"])
Q("AIA.Art73.1", "Article 73(1), Article 3(49)", "Define serious incident criteria and detection triggers",
  "Providers report any serious incident to the market surveillance authorities of the Member State where it occurred. A serious incident includes death or serious harm to health, serious and irreversible disruption of critical infrastructure, infringement of fundamental rights obligations under Union law, and serious harm to property or the environment.",
  ["Serious incident definition and triage criteria", "Detection triggers mapped to security and safety monitoring", "Escalation matrix"], maps={"iso27001": "A.5.24, A.5.25, A.6.8", "iso42001": "Annex A.8.4", "nist": "MANAGE 4.3"}, note=CH9)
Q("AIA.Art73.2", "Article 73(2), 73(5)", "Report within 15 days of awareness, with an initial incomplete report where needed",
  "Report immediately after establishing a causal link or its reasonable likelihood, and in any event not later than 15 days after the provider or deployer becomes aware, taking account of severity. An incomplete initial report followed by a complete one is allowed.",
  ["Incident reporting procedure with 15-day clock", "Report templates (initial and complete)", "Sample drill record"], maps={"iso27001": "A.5.26, A.5.27"}, note=CH9)
Q("AIA.Art73.3", "Article 73(3)", "Report widespread infringements and critical infrastructure disruptions within two days",
  "In the event of a widespread infringement or a serious and irreversible disruption of critical infrastructure (Article 3, point (49)(b)), report immediately and not later than two days after awareness.",
  ["Two-day escalation path", "On-call contact list for regulator notification"], maps={"iso27001": "A.5.26"}, note=CH9)
Q("AIA.Art73.4", "Article 73(4)", "Report a death within 10 days",
  "In the event of the death of a person, report immediately after establishing or suspecting a causal relationship, and not later than 10 days after awareness.",
  ["Ten-day escalation path for fatal incidents"], note=CH9)
Q("AIA.Art73.5", "Article 73(6)", "Investigate, assess risk and avoid altering the system before informing authorities",
  "After reporting, promptly investigate the incident, including a risk assessment and corrective action, cooperate with authorities and notified bodies, and do not alter the AI system in a way that may affect evaluation of causes before informing the authorities.",
  ["Investigation report", "Forensic preservation procedure for AI systems (model, logs, data snapshots)", "Authority cooperation log"], focus=["INC", "CYB"], maps={"iso27001": "A.5.28, A.5.26"}, note=CH9)
Q("AIA.Art73.6", "Article 73(7) to 73(10), Article 75(1a)", "Apply the correct reporting channel and limited reporting scope",
  "Where equivalent sector reporting exists, Annex III providers report only fundamental-rights-related incidents (point (49)(c)) under the AI Act. Medical device systems report to the national authority designated by the Member State. Systems supervised by the AI Office report to the AI Office.",
  ["Reporting channel decision record per system", "Regulator contact register"], focus=["INC", "CONF"], owner="Compliance",
  note=CH9 + " " + OMN + " Article 75(1a) added the AI Office reporting channel.")
Q("AIA.Art73.7", "Article 26(5), Article 73", "Coordinate reporting between deployer and provider",
  "Deployers inform the provider, then importer or distributor and authorities of serious incidents. If the provider cannot be reached, the deployer applies Article 73 as the reporting party.",
  ["Deployer-provider incident notification clause in contracts", "Joint incident response runbook"], roles=["DEP"], focus=["INC", "SUPPLY"], owner="Procurement", maps={"iso27001": "A.5.20, A.5.24"})

H(2, "AIA.Art86", "Article 86: Right to explanation of individual decision-making")
Q("AIA.Art86.1", "Article 86(1) to 86(3)", "Give affected persons a clear and meaningful explanation on request",
  "Where a deployer decision based on the output of an Annex III system (except point 2) produces legal effects or similarly significantly affects a person adversely, provide the person with clear and meaningful explanations of the role of the AI system in the decision and the main elements of the decision. Applies only where not otherwise provided by Union law.",
  ["Explanation request procedure and response template", "Decision record with AI contribution documented", "Response time tracking"], roles=["DEP"], focus=["TRANS", "PRIV", "RIGHTS"], owner="DPO",
  maps={"gdpr": "Art. 13(2)(f), 15(1)(h), 22", "iso42001": "Annex A.8.2"}, note=CH9)

# ---------------- Penalties (information) and timeline ----------------
H(1, "AIA.CH12", "Chapter XII and XIII: Penalties, transition and application dates")
H(2, "AIA.Art99", "Article 99: Penalty exposure (informational)")
ctx(risk="ALL", applies=D_2025_08, roles=["ANY"], owner="Compliance", focus=["GOV"])
Q("AIA.Art99.1", "Article 99(3) to 99(6a)", "Record penalty exposure in the compliance risk assessment",
  "Penalty caps: up to EUR 35 million or 7 percent of worldwide annual turnover for prohibited practices; up to EUR 15 million or 3 percent for most operator obligations (providers, authorised representatives, importers, distributors, deployers, notified bodies, transparency); up to EUR 7.5 million or 1 percent for supplying incorrect information. For SMEs and small mid-caps the lower amount applies. Member States set national penalty rules.",
  ["Compliance risk register entry quantifying exposure", "Board or committee briefing on AI Act penalties"], imp="recommended", maps={"iso42001": "Cl. 6.1.2"},
  note=OMN + " Article 99(4)(da) adds Article 25(2) and (4) obligations. Small mid-cap enterprises receive the lower-of cap treatment. Penalties for GPAI providers sit in Article 101, applicable from 2 August 2026.")
H(2, "AIA.Art111-113", "Articles 111 and 113: Transition and application dates (informational)")
Q("AIA.Art111.1", "Article 111(2), Article 113", "Plan against the current application dates and transitional rules",
  "Application dates after Regulation (EU) 2026/1744: prohibitions and AI literacy from 2 February 2025; GPAI obligations and penalties from 2 August 2025; transparency (Article 50) from 2 August 2026 (Article 50(2) marking for systems already on the market by 2 December 2026); new Article 5 prohibitions on intimate imagery and child sexual abuse material from 2 December 2026; Annex III high-risk requirements from 2 December 2027; Annex I high-risk requirements from 2 August 2028. High-risk systems placed on the market before the application date are caught only on significant design changes; public authority systems must comply by 2 August 2030. GPAI models placed on the market before 2 August 2025 must comply by 2 August 2027.",
  ["AI Act compliance roadmap with dated milestones", "Inventory flagging systems placed on the market before application dates", "Significant design change trigger criteria"], imp="recommended", focus=["GOV"], owner="AI Governance Lead",
  note=OMN + " Verify dates against the consolidated text before publication.")

