"""Core helpers and taxonomy for the EU AI Act checklist data."""

FOCUS = {
    "CYB": "Information & Cyber Security",
    "PRIV": "Data Privacy & Protection",
    "GOV": "AI Governance & Risk Management",
    "DATA": "Data Governance & Quality",
    "TRANS": "Transparency & Human Oversight",
    "DOC": "Documentation & Record-keeping",
    "INC": "Incident Management & Post-market Monitoring",
    "CONF": "Conformity, Registration & Authority Cooperation",
    "SUPPLY": "Supply Chain & Third Parties",
    "LIT": "AI Literacy & Training",
    "PROH": "Prohibited Practices",
    "RIGHTS": "Fundamental Rights & Non-discrimination",
}

ROLES = {
    "PROV": "Provider of a high-risk AI system",
    "DEP": "Deployer of a high-risk AI system",
    "IMP": "Importer",
    "DIST": "Distributor",
    "AREP": "Authorised representative",
    "GPAI": "Provider of a general-purpose AI model",
    "GPAI-SR": "Provider of a GPAI model with systemic risk",
    "ANY": "Any provider or deployer of an AI system",
    "PROV-ANY": "Provider of any AI system (including limited-risk)",
    "DEP-ANY": "Deployer of any AI system (including limited-risk)",
    "PUB": "Public authority or private entity providing public services",
    "LEA": "Law enforcement authority",
}

RISK = {
    "ALL": "All AI systems",
    "PROHIBITED": "Prohibited practice",
    "HIGH": "High-risk AI system",
    "LIMITED": "Transparency (limited-risk) AI system",
    "GPAI": "General-purpose AI model",
    "GPAI-SR": "GPAI model with systemic risk",
}

# Application dates after Regulation (EU) 2026/1744 (Digital Omnibus on AI)
D_HR = "2027-12-02 (Annex III systems); 2028-08-02 (Annex I systems)"
D_2025_02 = "2025-02-02"
D_2025_08 = "2025-08-02"
D_2026_08 = "2026-08-02"
D_2026_12 = "2026-12-02"

ROWS = []
_ctx = {"risk": "HIGH", "applies": D_HR, "roles": ["PROV"], "owner": "Compliance", "focus": ["GOV"]}


def ctx(**kw):
    _ctx.update(kw)


def H(depth, ref, name, description=None):
    ROWS.append({"depth": depth, "ref_id": ref, "name": name, "description": description, "assessable": False})


def Q(ref, src, name, desc, ev, focus=None, roles=None, risk=None, applies=None, imp="mandatory",
      owner=None, maps=None, note=None, depth=3):
    ROWS.append({
        "depth": depth, "ref_id": ref, "name": name, "description": desc, "assessable": True,
        "source_ref": src, "importance": imp, "owner": owner or _ctx["owner"],
        "evidence": ev, "focus": focus or _ctx["focus"], "roles": roles or _ctx["roles"],
        "risk_class": risk or _ctx["risk"], "applies_from": applies or _ctx["applies"],
        "maps": maps or {}, "annotation": note,
    })
