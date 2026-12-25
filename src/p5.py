from core import *
OMN = "Amended by Regulation (EU) 2026/1744 (Digital Omnibus on AI)."
H(1, "AIA.CH7-9x", "Chapter III Section 5 and Chapter IX: Standards, corrective action and enforcement interfaces")
H(2, "AIA.Art40-42", "Articles 40 to 42: Standards and presumption of conformity")
ctx(risk="HIGH", applies=D_HR, roles=["PROV"], owner="Compliance", focus=["CONF"])
Q("AIA.Art40.1", "Article 40(1), 41", "Track harmonised standards and justify use of common specifications",
  "Where harmonised standards are published in the Official Journal, conformity with them gives a presumption of conformity with the covered requirements. Common specifications, where adopted and followed, can also give a presumption of conformity for covered requirements; assess the relevant conditions.",
  ["Standards watch register (CEN-CENELEC JTC 21 outputs)", "Mapping of applied standards to Chapter III Section 2 requirements"], imp="recommended", maps={"iso42001": "Cl. 4.1"})
Q("AIA.Art42.1", "Article 42(1)", "Document use of data matching the intended geographical, behavioural, contextual and functional setting",
  "Systems trained and tested on data reflecting the specific setting of intended use are presumed to comply with Article 10(4). Keep evidence of this representativeness to rely on the presumption.",
  ["Dataset representativeness analysis", "Intended setting description in technical documentation"], focus=["DATA"], imp="recommended", maps={"iso42001": "Annex A.7.4"})
Q("AIA.Art42.2", "Article 42(2), 42(3)", "Use a cybersecurity certification or Cyber Resilience Act compliance to support Article 15",
  "High-risk systems certified under a Regulation (EU) 2019/881 cybersecurity scheme, with references published in the Official Journal, are presumed to comply with the Article 15 cybersecurity requirements to the extent covered. Systems in scope of Regulation (EU) 2024/2847 (Cyber Resilience Act) meeting Article 12(1) conditions are deemed compliant with the Article 15 cybersecurity requirements.",
  ["Cybersecurity certificate or statement of conformity with scope mapping", "Cyber Resilience Act conformity documentation", "Gap analysis for Article 15 requirements not covered"], focus=["CYB", "CONF"], imp="recommended", owner="CISO",
  maps={"iso27001": "Cl. 4.3, A.5.8", "iso42001": "Annex A.6.2.4"},
  note=OMN + " Article 42(3) was added for the Cyber Resilience Act. Interpretation needed: scope of the Cyber Resilience Act presumption.")

H(2, "AIA.Art79-83", "Articles 79 to 83: Corrective action and formal non-compliance")
ctx(risk="ALL", applies="2026-08-02 (formal); applies to systems as their obligations apply", roles=["ANY"], owner="Compliance", focus=["CONF", "INC"])
Q("AIA.Art79.1", "Article 79(2), 79(4), Article 82(2)", "Cooperate and apply corrective action across all affected systems on authority request",
  "Cooperate with the market surveillance authority during evaluation. When required, take all appropriate corrective actions, withdraw or recall the system within the prescribed period (at most 15 working days unless otherwise provided), and apply them to all concerned systems made available on the Union market.",
  ["Corrective action and recall procedure", "Authority request response playbook", "Inventory of deployed instances by customer and member state"], maps={"iso42001": "Cl. 10.2", "iso27001": "Cl. 10.2"})
Q("AIA.Art83.1", "Article 83(1), 83(2)", "Keep formal conformity artefacts complete to avoid formal non-compliance findings",
  "Be ready to remedy formal non-compliance within the prescribed period: CE marking, EU declaration of conformity, EU database registration, authorised representative appointment and availability of technical documentation.",
  ["Formal compliance checklist per system", "Document availability test (retrieval within request timeframe)"], roles=["PROV"], risk="HIGH", imp="recommended", focus=["CONF", "DOC"], applies=D_HR)

H(2, "AIA.Art85-87", "Articles 85 to 87: Complaints and whistleblowing")
Q("AIA.Art85.1", "Article 85", "Provide a route to handle complaints about AI Act infringements",
  "Any person who considers there has been an infringement may complain to the market surveillance authority. Operators benefit from an internal complaint channel that resolves issues before they escalate.",
  ["Internal AI complaint channel and handling procedure", "Complaint register with resolution times"], roles=["ANY"], imp="recommended", focus=["RIGHTS", "GOV"], owner="Compliance", applies="2026-08-02")
Q("AIA.Art87.1", "Article 87, Directive (EU) 2019/1937", "Ensure the whistleblowing channel covers AI Act infringements",
  "Directive (EU) 2019/1937 applies to reporting infringements of the AI Act and protects reporting persons. Extend the internal whistleblowing scope and training to include AI Act infringements.",
  ["Whistleblowing policy including AI Act scope", "Channel and anti-retaliation procedure"], roles=["ANY"], imp="recommended", focus=["GOV", "RIGHTS"], owner="Legal", applies="2026-08-02", maps={"iso42001": "Cl. 5.3"})

