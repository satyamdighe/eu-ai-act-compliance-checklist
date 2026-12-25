"""Applicability metadata for assessment candidates (not a legal decision engine)."""
from core import ROLES

# Broad tags match more specific roles. Public/law-enforcement users must also
# select their system role; acting as a public body alone does not imply high risk.
ROLE_CHILDREN = {
    "ANY": ["PROV-ANY", "DEP-ANY", "PROV", "DEP"],
    "PROV-ANY": ["PROV"],
    "DEP-ANY": ["DEP"],
    "GPAI": ["GPAI-SR"],
}
DERIVED = {"AIA.Art10.8", "AIA.Art10.9", "AIA.Art12.4",
           "AIA.Art26.14", "AIA.Art72.4", "AIA.Art85.1", "AIA.Art87.1",
           "AIA.Art6.1", "AIA.Art51.1", "AIA.Art83.1"}
INFORMATIONAL = {"AIA.Art99.1", "AIA.Art111.1", "AIA.Art2.1", "AIA.Art2.2", "AIA.Art2.3", "AIA.Art50.5"}
ANNEX_III_ONLY = {"AIA.Art6.2", "AIA.Art16.9", "AIA.Art26.9",
                  "AIA.Art26.12", "AIA.Art27.1", "AIA.Art27.2",
                  "AIA.Art27.3", "AIA.Art27.4", "AIA.Art27.5", "AIA.Art49.1",
                  "AIA.Art49.2", "AIA.Art86.1"}
ANNEX_I_ONLY = {"AIA.Art11.3", "AIA.Art25.3", "AIA.Art43.2"}
SECTION_5 = {"AIA.Art40.1", "AIA.Art42.1", "AIA.Art42.2", "AIA.Art43.1",
             "AIA.Art43.2", "AIA.Art43.3", "AIA.Art47.1", "AIA.Art48.1",
             "AIA.Art49.1", "AIA.Art49.2"}
CH9 = {"AIA.Art79.1", "AIA.Art83.1", "AIA.Art85.1", "AIA.Art87.1",
       "AIA.Art86.1"}
OPEN_SOURCE = {"AIA.Art53.1", "AIA.Art53.2", "AIA.Art54.1"}
HIGH_RISK_LEGACY = ("Article 111(2): where placed on the market or put into service before "
                    "the relevant application date, high-risk systems generally become subject "
                    "to the Act on significant design changes from that date; systems intended "
                    "for public authorities must comply by 2030-08-02. Article 111(1) separately "
                    "covers specified Annex X IT systems by 2030-12-31. Prohibitions remain applicable.")
ANNEX_I_B_LIMIT = ("Article 2(2): Annex I Section B product systems have limited direct "
                   "application of the Act. Check sector legislation, Article 6(1), Article 60a "
                   "and Articles 102-112; do not apply the full high-risk checklist automatically.")

TRANSITION_RULES = {
    "high_risk_existing": {"date": None, "condition": "Already placed on market or put into service before the relevant Chapter III date; significant design changes from that date", "legal_basis": "Article 111(2)", "effect": "Act applies on significant design changes, subject to public-authority rule and Article 5"},
    "public_authority_systems": {"date": "2030-08-02", "condition": "High-risk systems intended for use by public authorities", "legal_basis": "Article 111(2)", "effect": "Compliance deadline for relevant existing systems"},
    "annex_x_systems": {"date": "2030-12-31", "condition": "Annex X large-scale IT system components placed on market or put into service before 2027-08-02", "legal_basis": "Article 111(1)", "effect": "Compliance deadline"},
}
def descendants(roles):
    selected = set(roles)
    while True:
        expanded = selected | {child for r in selected for child in ROLE_CHILDREN.get(r, [])}
        if expanded == selected:
            return [r for r in ROLES if r in expanded]
        selected = expanded

def rule(date, condition, basis, status="specified"):
    return {"date": date, "condition": condition, "legal_basis": basis, "status": status}

def enrich(r):
    ref, src, original = r["ref_id"], r["source_ref"], r["applies_from"]
    annotation = r.get("annotation") or ""
    art = ref.split(".")[1]
    high = r["risk_class"] == "HIGH"
    kind = ("implementation_control" if ref in DERIVED else
            "informational" if ref in INFORMATIONAL else
            "optional_route" if r["importance"] == "recommended" else
            "statutory_requirement")
    importance = "recommended" if kind in ("implementation_control", "informational", "optional_route") else r["importance"]
    conditions = []
    flags = []
    if "interpretation needed" in annotation.lower():
        flags.append("interpretation")
    if high or ref in ANNEX_III_ONLY or ref in ANNEX_I_ONLY or art == "Art6":
        conditions += [ANNEX_I_B_LIMIT, HIGH_RISK_LEGACY]
    if ref in ANNEX_III_ONLY:
        conditions.append("Annex III use case only; check the source provision and any exceptions.")
    if ref in ANNEX_I_ONLY:
        conditions.append("Annex I Section A product system only; check applicable sector law.")
    if ref.startswith("AIA.Art27."):
        conditions.append("FRIA scope: public-law bodies, private public-service providers and deployers of Annex III points 5(b) or 5(c); exclude Annex III point 2.")
    if ref == "AIA.Art26.10":
        conditions.append("Only where a DPIA is required under the applicable data protection law.")
    if ref == "AIA.Art26.7":
        conditions.append("Only automatically generated logs under deployer control; law may provide otherwise. Financial institutions retain them with sector documentation.")
    if ref == "AIA.Art25.1":
        conditions.append("Only where the operator meets the Article 25 provider-transition criteria.")
    if ref in OPEN_SOURCE:
        conditions.append("Article 53(2) / 54(6), as applicable: qualifying free and open-source models require publicly available parameters, architecture and usage information; no exemption for systemic risk.")
    if ref == "AIA.Art54.1":
        conditions.append("Third-country GPAI provider only; assess the representative's separate tasks.")
    if ref == "AIA.Art50.4":
        conditions.append("Public-interest text disclosure exception requires human review or editorial control AND a natural or legal person holding editorial responsibility; statutory criminal-law exception also applies.")
    if art == "Art4a":
        dates = [rule("2026-07-27", "Amending act entered into force; confirm applicability with counsel", "Regulation (EU) 2026/1744; Article 4a", "review_required")]
        flags.append("application_date")
        conditions.append("Only if special-category data are exceptionally processed for bias detection/correction. Article 4a(1) applies to high-risk providers; paragraph 2 covers high-risk deployers and other AI system/model providers and deployers where stricter harm/discrimination necessity and all paragraph 1 safeguards are met. Other data must be insufficient. No general duty to perform such processing.")
    elif ref in SECTION_5 or ref in CH9 or art in ("Art72", "Art73"):
        dates = [rule("2026-08-02", "General formal application date; assess operative trigger and interaction with high-risk obligations where relevant", "Article 113; relevant source provision", "review_required")]
        flags.append("application_date")
        conditions.append("Event, role and upstream obligation may determine operative applicability; do not treat the formal date as a standalone deadline.")
    elif r["risk_class"] in ("GPAI", "GPAI-SR"):
        dates = [rule("2025-08-02", "GPAI models placed on market on or after 2025-08-02", "Article 113(b)"),
                 rule("2027-08-02", "GPAI models placed on market before 2025-08-02", "Article 111(3)")]
    elif ref == "AIA.Art50.2":
        dates = [rule("2026-08-02", "Systems placed on market on or after 2026-08-02", "Articles 50(2), 113"),
                 rule("2026-12-02", "Systems placed on market before 2026-08-02", "Article 111(4)")]
    elif ref == "AIA.Art111.1":
        dates = []
        conditions.append("Planning reference only: use the timeline and evaluate Article 111 transitional provisions separately.")
    elif "Annex III systems" in original or "Annex I systems" in original:
        dates = []
        if ref not in ANNEX_I_ONLY and "Annex III systems" in original:
            dates.append(rule("2027-12-02", "Annex III high-risk system (or Annex III classification obligation where relevant)", "Article 113(c)(i)"))
        if ref not in ANNEX_III_ONLY and "Annex I systems" in original:
            dates.append(rule("2028-08-02", "Annex I Section A high-risk product system; check sector scope", "Article 113(c)(ii)"))
    else:
        import re
        date = re.search(r"\d{4}-\d{2}-\d{2}", original)
        dates = [rule(date.group(), "Subject to role, source-provision scope and exceptions", "Article 113")] if date else []
        if "sandboxes operational" in original:
            conditions.append("Sandbox availability milestone is not a second operator deadline.")
    roles = r["roles"]
    if art == "Art4a":
        roles = ["PROV-ANY", "DEP-ANY", "GPAI"]
    if ref in ("AIA.Art2.1", "AIA.Art2.2", "AIA.Art2.3", "AIA.Art99.1"):
        roles = list(ROLES)
    if ref == "AIA.Art6.2":
        roles = ["PROV-ANY"]
    if ref == "AIA.Art49.2":
        roles = ["PROV-ANY"]
    date_note = "; ".join(f"{x['date']} ({x['condition']})" for x in dates) or "Multiple dates; see timeline and Article 111"
    if (high or ref in ANNEX_III_ONLY or ref in ANNEX_I_ONLY) and "application_date" not in flags:
        date_note += "; Article 111 transition and Article 2(2) sector scope may modify applicability"
    return {"roles": roles, "matching_roles": descendants(roles), "requirement_type": kind,
            "importance": importance, "review_status": "review_required" if flags else "not_flagged",
            "review_reasons": sorted(set(flags)), "application_dates": dates,
            "applies_from": dates[0]["date"] if len(dates) == 1 and dates[0]["status"] == "specified" else None,
            "applies_from_note": date_note, "applicability_conditions": conditions,
            "transition_rule_refs": list(TRANSITION_RULES) if high or ref in ANNEX_III_ONLY or ref in ANNEX_I_ONLY else []}

def applicability_text(r):
    return " ".join(r["applicability_conditions"]) or "Check source provision, intended purpose, role, scope and exceptions."
