#!/usr/bin/env python3
"""Build all EU AI Act checklist outputs from the data modules in this folder.

Usage: python src/build.py            (run from the repository root)
Writes:
  data/eu-ai-act.checklist.json            neutral JSON (importable into any GRC tool)
  data/eu-ai-act.schema.json               JSON Schema for the file above
  dist/ciso-assistant/eu-ai-act-2024-1689.xlsx   CISO Assistant v2 library workbook
  dist/excel/EU-AI-Act-Compliance-Checklist.xlsx
  dist/csv/eu-ai-act-checklist.csv
"""
import csv, json, re, sys
import yaml
from pathlib import Path
from datetime import date
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule
from openpyxl.utils import get_column_letter

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import core, p1, p2, p3, p4, p5  # noqa: E402,F401  (importing fills core.ROWS)
from core import ROWS, FOCUS, ROLES, RISK  # noqa: E402
from applicability import enrich, applicability_text, ROLE_CHILDREN, TRANSITION_RULES  # noqa: E402

VERSION = "1.1.0"
LIBRARY_VERSION = 2
FW = {
    "ref_id": "EU-AI-ACT-2024-1689",
    "name": "EU AI Act (Regulation (EU) 2024/1689) Compliance Checklist",
    "version": VERSION,
    "locale": "en",
    "description": ("Assessable compliance requirements and implementation controls for Regulation (EU) 2024/1689 (Artificial Intelligence Act), "
                    "reflecting amendments by Regulation (EU) 2026/1744 (Digital Omnibus on AI). Each row is tagged with "
                    "roles, risk class and focus areas (including Information & Cyber Security and Data Privacy & Protection). "
                    "Unofficial and not legal advice."),
    "source_url": "https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng",
    "source_title": "Regulation (EU) 2024/1689 of the European Parliament and of the Council of 13 June 2024 (OJ L, 2024/1689, 12.7.2024)",
    "amending_sources": [{
        "title": "Regulation (EU) 2026/1744 (Digital Omnibus on AI), OJ 24.7.2026, in force 27.7.2026",
        "url": "https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng"}],
    "license": "CC-BY-4.0",
    "copyright": "Checklist content CC BY 4.0. Underlying legal text (c) European Union, reused under Commission Decision 2011/833/EU.",
    "provider": "Unofficial community checklist",
    "disclaimer": ("This checklist is an unofficial aid. It is not legal advice. Suggested evidence, owners, role tags and "
                   "framework mappings are suggestions to be validated by qualified reviewers. The authentic legal text is the "
                   "Official Journal publication."),
    "mappings_disclaimer": "Mappings to ISO/IEC 27001:2022, ISO/IEC 42001:2023, NIST AI RMF 1.0 and GDPR are indicative and for reviewer validation.",
}

TIMELINE = [
    ("2024-08-01", "Regulation (EU) 2024/1689 enters into force", "Art. 113", "All"),
    ("2025-02-02", "Chapters I and II apply: scope, AI literacy (Art. 4) and prohibited practices (Art. 5)", "Art. 113(3)(a) as amended", "Prohibitions, literacy"),
    ("2025-08-02", "Chapter III Section 4, Chapter V, Chapter VII, Chapter XII (except Article 101), and Article 78 apply", "Art. 113(3)(b)", "GPAI providers"),
    ("2026-07-27", "Regulation (EU) 2026/1744 in force. Articles 102 to 110 (amending acts) apply", "Reg. 2026/1744; Art. 113(3)(d)", "All"),
    ("2026-08-02", "General date of application. Article 50 transparency applies. Chapter IX is formally applicable (operative for high-risk systems, interpretation needed)", "Art. 113", "Limited-risk, GPAI"),
    ("2026-12-02", "New prohibitions Art. 5(1)(ba) and (bb) apply. Legacy generative systems must comply with Art. 50(2) marking", "Art. 113(3)(a) as amended; Art. 111(4)", "Providers of generative AI"),
    ("2027-08-02", "GPAI models placed on the market before 2025-08-02 must comply. National sandboxes operational", "Art. 111(3); Art. 57(1) as amended", "GPAI providers"),
    ("2027-09-02", "Commission guidance and template on post-market monitoring plan due", "Art. 72(3) as amended", "High-risk providers"),
    ("2027-12-02", "Chapter III Sections 1 to 3 (except Art. 6(5)) apply to Annex III high-risk systems", "Art. 113(3)(c)(i) as amended", "High-risk (Annex III)"),
    ("2028-08-02", "Chapter III Sections 1 to 3 (except Art. 6(5)) apply to Annex I high-risk systems; Section B has limited direct scope under Art. 2(2)", "Art. 113(3)(c)(ii) as amended", "High-risk (Annex I)"),
    ("2030-08-02", "High-risk systems intended for public authorities placed on the market earlier must comply", "Art. 111(2) as amended", "Public authorities"),
    ("2030-12-31", "AI components of large-scale IT systems in Annex X placed on the market before 2027-08-02 must comply", "Art. 111(1)", "Public authorities"),
]

SOURCE_NOTES = {
    "authenticity": ("Use the Official Journal acts as the authentic legal texts. The EUR-Lex consolidated "
                     "version of 27 July 2026 is a convenient reference but has no independent legal effect: "
                     "https://eur-lex.europa.eu/eli/reg/2024/1689/2026-07-27/eng"),
    "omnibus": ("Regulation (EU) 2026/1744 (Digital Omnibus on AI) amends the Act. Application dates, AI literacy (Art. 4), a new Art. 4a, "
                "Art. 10(5), Art. 17, Art. 25, Art. 27(4), Art. 42(3), Art. 50, Art. 72(3), Art. 99 and Annex VIII were changed. "
                "This checklist uses the amended text and flags amended rows in the notes."),
    "interpretation": ("Chapter III Section 4 is expressly covered by Article 113(b) from 2025-08-02. Section 5 and Chapter IX fall outside the new Section 1-3 dates. "
                       "The formal general date is 2026-08-02, but row-specific operation and transitional rules require assessment. Rows are flagged "
                       "for interpretation or application-date review; confirm with counsel."),
}

# Provisions deliberately not turned into checklist rows
COVERAGE_SKIPPED = [
    ("Art. 1", "Subject matter, no operator obligation"),
    ("Art. 3", "Definitions, used for interpretation only"),
    ("Art. 7", "Commission power to amend Annex III"),
    ("Art. 28 to 39", "Notified authorities and notified bodies (relevant only if you are a notified body)"),
    ("Art. 44 to 46", "Certificates and derogations issued by notified bodies or authorities"),
    ("Art. 56, 57, 58", "Codes of practice process and sandbox set-up (Commission and Member State duties)"),
    ("Art. 60a", "New Annex I Section B real-world testing route: not yet converted; review separately where relevant"),
    ("Art. 62 and 63", "Support measures for SMEs and derogations (Member State duties)"),
    ("Art. 64 to 70", "Governance: AI Office, Board, scientific panel, national authorities"),
    ("Art. 71", "EU database (Commission duty; provider registration is covered by Art. 49)"),
    ("Art. 74 to 78, 80, 81, 84", "Market surveillance powers and procedures (authority duties). Operator cooperation is covered by Art. 21 and 79"),
    ("Art. 88 to 94", "Enforcement of GPAI obligations (Commission duties)"),
    ("Art. 95 and 96", "Voluntary codes of conduct and Commission guidelines"),
    ("Art. 97 and 98", "Delegated acts and committee procedure"),
    ("Art. 99(1), 99(2), 100, 101", "National penalty rules, EU institution fines and GPAI fines (informational row Art. 99 covers exposure)"),
    ("Art. 102 to 110", "Amendments to other EU acts (apply from 2026-07-27)"),
    ("Art. 112", "Evaluation and review; Article 113 dates are included in the timeline"),
]


# ------------------------------------------------------------------ data prep
def first_date(s):
    m = re.search(r"\d{4}-\d{2}-\d{2}", s or "")
    return m.group(0) if m else None


def build_records():
    out, sec, chap = [], "", ""
    for r in ROWS:
        if r["depth"] == 1:
            chap, sec = r["name"], ""
        elif r["depth"] == 2:
            sec = r["name"]
        rec = {"ref_id": r["ref_id"], "depth": r["depth"], "assessable": r["assessable"],
               "name": r["name"], "description": r.get("description")}
        if r["assessable"]:
            rec.update({
                "chapter": chap, "section": sec,
                "source_ref": r["source_ref"],
                "importance": r["importance"],
                "roles": r["roles"],
                "risk_class": r["risk_class"],
                "focus_areas": r["focus"],
                "primary_focus": r["focus"][0],
                "applies_from": first_date(r["applies_from"]),
                "applies_from_note": r["applies_from"],
                "typical_evidence": r["evidence"],
                "suggested_owner": r["owner"],
                "mappings": {k: v for k, v in r["maps"].items()},
                "annotation": r["annotation"],
            })
            rec.update(enrich(r))
        out.append(rec)
    return out


def validate(recs):
    errs = []
    seen, last = set(), 0
    for r in recs:
        if r["ref_id"] in seen:
            errs.append(f"duplicate {r['ref_id']}")
        seen.add(r["ref_id"])
        if r["depth"] > last + 1:
            errs.append(f"depth jump at {r['ref_id']}")
        last = r["depth"]
        if r["assessable"]:
            if not r["source_ref"]: errs.append(f"no source_ref {r['ref_id']}")
            if not r["typical_evidence"]: errs.append(f"no evidence {r['ref_id']}")
            for f in r["focus_areas"]:
                if f not in FOCUS: errs.append(f"bad focus {f} {r['ref_id']}")
            for x in r["roles"] + r["matching_roles"]:
                if x not in ROLES: errs.append(f"bad role {x} {r['ref_id']}")
            if r["risk_class"] not in RISK: errs.append(f"bad risk {r['risk_class']} {r['ref_id']}")
    blob = json.dumps(recs, ensure_ascii=False) + json.dumps(FW, ensure_ascii=False)
    if "\u2014" in blob or "\u2013" in blob:
        errs.append("dash character found")
    return errs


def coverage_articles(recs):
    arts = set()
    for r in recs:
        if r["assessable"]:
            m = re.match(r"AIA\.Art(\w+)\.", r["ref_id"])
            if m: arts.add(m.group(1))
    return sorted(arts, key=lambda x: (int(re.match(r"\d+", x).group(0)), x))


# ------------------------------------------------------------------ JSON + schema
def write_json(recs):
    doc = {
        "$schema": "./eu-ai-act.schema.json",
        "schema_version": "1.1",
        "framework": FW,
        "taxonomy": {
            "focus_areas": [{"code": k, "name": v} for k, v in FOCUS.items()],
            "roles": [{"code": k, "name": v} for k, v in ROLES.items()],
            "risk_classes": [{"code": k, "name": v} for k, v in RISK.items()],
            "role_note": "Roles describe candidates, not automatic applicability. Select matching_roles for inherited filters; select each actual role and assess source conditions.",
            "role_inheritance": ROLE_CHILDREN,
        },
        "timeline": [{"date": d, "event": e, "legal_basis": b, "audience": a} for d, e, b, a in TIMELINE],
        "transition_rules": TRANSITION_RULES,
        "coverage": {
            "articles_with_rows": coverage_articles(recs),
            "provisions_not_converted": [{"provisions": p, "reason": w} for p, w in COVERAGE_SKIPPED],
        },
        "requirements": recs,
    }
    (ROOT / "data").mkdir(exist_ok=True)
    (ROOT / "data/eu-ai-act.checklist.json").write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    schema = {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "$id": "https://raw.githubusercontent.com/satyamdighe/eu-ai-act-compliance-checklist/main/data/eu-ai-act.schema.json",
        "title": "Regulatory compliance checklist",
        "description": "Neutral, tool-independent checklist format: a framework header, a taxonomy, a hierarchical list of requirements and optional timeline.",
        "type": "object",
        "required": ["schema_version", "framework", "taxonomy", "requirements"],
        "properties": {
            "$schema": {"type": "string"},
            "schema_version": {"type": "string"},
            "framework": {"type": "object", "required": ["ref_id", "name", "version", "source_url", "license"],
                          "properties": {k: {"type": ["string", "array"]} for k in
                                         ["ref_id", "name", "version", "locale", "description", "source_url", "source_title",
                                          "amending_sources", "license", "copyright", "provider", "disclaimer", "mappings_disclaimer"]}},
            "taxonomy": {"type": "object", "required": ["focus_areas", "roles", "risk_classes"],
                         "properties": {k: {"type": "array", "items": {"$ref": "#/$defs/codeName"}}
                                        for k in ["focus_areas", "roles", "risk_classes"]}},
            "timeline": {"type": "array", "items": {"type": "object", "required": ["date", "event"],
                         "properties": {"date": {"type": "string", "format": "date"}, "event": {"type": "string"},
                                        "legal_basis": {"type": "string"}, "audience": {"type": "string"}}}},
            "transition_rules": {"type": "object"},
            "coverage": {"type": "object"},
            "requirements": {"type": "array", "minItems": 1, "items": {"$ref": "#/$defs/requirement"}},
        },
        "$defs": {
            "codeName": {"type": "object", "required": ["code", "name"],
                         "properties": {"code": {"type": "string"}, "name": {"type": "string"}}},
            "requirement": {
                "type": "object",
                "required": ["ref_id", "depth", "assessable", "name"],
                "properties": {
                    "ref_id": {"type": "string"},
                    "depth": {"type": "integer", "minimum": 1},
                    "assessable": {"type": "boolean"},
                    "name": {"type": "string"},
                    "description": {"type": ["string", "null"]},
                    "chapter": {"type": "string"}, "section": {"type": "string"},
                    "source_ref": {"type": "string"},
                    "importance": {"enum": ["mandatory", "recommended", "nice_to_have"]},
                    "roles": {"type": "array", "items": {"type": "string"}},
                    "matching_roles": {"type": "array", "items": {"type": "string"}, "minItems": 1, "uniqueItems": True},
                    "requirement_type": {"enum": ["statutory_requirement", "implementation_control", "optional_route", "informational"]},
                    "review_status": {"enum": ["review_required", "not_flagged"]},
                    "review_reasons": {"type": "array", "items": {"enum": ["interpretation", "application_date"]}, "uniqueItems": True},
                    "application_dates": {"type": "array", "items": {"type": "object",
                        "required": ["date", "condition", "legal_basis", "status"],
                        "properties": {"date": {"type": "string", "format": "date"}, "condition": {"type": "string"},
                                       "legal_basis": {"type": "string"}, "status": {"enum": ["specified", "review_required"]}}}},
                    "applicability_conditions": {"type": "array", "items": {"type": "string"}},
                    "transition_rule_refs": {"type": "array", "items": {"type": "string"}},
                    "risk_class": {"type": "string"},
                    "focus_areas": {"type": "array", "items": {"type": "string"}, "minItems": 1},
                    "primary_focus": {"type": "string"},
                    "applies_from": {"type": ["string", "null"], "format": "date"},
                    "applies_from_note": {"type": "string"},
                    "typical_evidence": {"type": "array", "items": {"type": "string"}},
                    "suggested_owner": {"type": "string"},
                    "mappings": {"type": "object", "properties": {k: {"type": "string"} for k in ["iso27001", "iso42001", "nist", "gdpr"]},
                                 "additionalProperties": {"type": "string"}},
                    "annotation": {"type": ["string", "null"]},
                },
                "if": {"properties": {"assessable": {"const": True}}},
                "then": {"required": ["source_ref", "importance", "roles", "matching_roles", "risk_class", "focus_areas", "typical_evidence", "requirement_type", "review_status", "review_reasons", "application_dates", "applicability_conditions", "transition_rule_refs"]},
            },
        },
    }
    (ROOT / "data/eu-ai-act.schema.json").write_text(json.dumps(schema, indent=2) + "\n", encoding="utf-8")
    return doc


# ------------------------------------------------------------------ CISO Assistant library
MAPNAMES = {"iso27001": "ISO/IEC 27001:2022", "iso42001": "ISO/IEC 42001:2023", "nist": "NIST AI RMF 1.0", "gdpr": "GDPR"}


def map_text(m):
    return "; ".join(f"{MAPNAMES.get(k, k)}: {v}" for k, v in m.items())


def build_ciso(recs):
    slug = "eu-ai-act-2024-1689"
    wb = Workbook(); ws = wb.active; ws.title = "library_meta"
    for row in [("type", "library"), ("urn", f"urn:custom:risk:library:{slug}"), ("version", str(LIBRARY_VERSION)), ("locale", "en"),
                ("ref_id", FW["ref_id"]), ("name", FW["name"]), ("description", FW["description"] + " Roles, risk classes and focus areas are implementation groups."),
                ("copyright", FW["copyright"]), ("provider", FW["provider"]), ("packager", "eu-ai-act-checklist")]:
        ws.append(row)
    m = wb.create_sheet("fwk_meta")
    for row in [("type", "framework"), ("base_urn", f"urn:custom:risk:req_node:{slug}"), ("urn", f"urn:custom:risk:framework:{slug}"),
                ("ref_id", FW["ref_id"]), ("name", FW["name"]), ("description", FW["description"]),
                ("implementation_groups_definition", "imp_grp")]:
        m.append(row)
    c = wb.create_sheet("fwk_content")
    c.append(["assessable", "depth", "ref_id", "name", "description", "annotation", "typical_evidence", "importance", "implementation_groups"])
    for r in recs:
        if not r["assessable"]:
            c.append([None, r["depth"], r["ref_id"], r["name"], r.get("description"), None, None, None, None]); continue
        ann = [f"Source: {r['source_ref']}",
               "Roles: " + ", ".join(ROLES[x] for x in r["roles"]),
               f"Risk class: {RISK[r['risk_class']]}",
               f"Applies from: {r['applies_from_note']}",
               f"Requirement type: {r['requirement_type']}; review status: {r['review_status']}",
               f"Applicability: {applicability_text(r)}",
               "Focus areas: " + ", ".join(FOCUS[x] for x in r["focus_areas"]),
               f"Suggested owner: {r['suggested_owner']}"]
        if r["mappings"]:
            ann.append("Indicative mappings (for reviewer validation): " + map_text(r["mappings"]))
        if r["annotation"]:
            ann.append("Note: " + r["annotation"])
        groups = [f"role_{x}" for x in r["matching_roles"]] + [f"focus_{x}" for x in r["focus_areas"]] + [f"risk_{r['risk_class']}"]
        if r["risk_class"] == "GPAI":
            groups.append("risk_GPAI-SR")
        c.append(["x", r["depth"], r["ref_id"], r["name"], r["description"], "\n".join(ann),
                  "\n".join(r["typical_evidence"]), r["importance"], ",".join(groups)])
    gm = wb.create_sheet("imp_grp_meta"); gm.append(["type", "implementation_groups"]); gm.append(["name", "imp_grp"])
    gc = wb.create_sheet("imp_grp_content"); gc.append(["ref_id", "name", "description"])
    for k, v in ROLES.items():
        gc.append([f"role_{k}", f"Role: {v}", "Candidate role filter includes inherited broad tags; select all actual roles and verify applicability conditions."])
    for k, v in FOCUS.items():
        gc.append([f"focus_{k}", f"Focus: {v}", "Focus area filter."])
    for k, v in RISK.items():
        gc.append([f"risk_{k}", f"Risk class: {v}", "Risk class filter."])
    (ROOT / "dist/ciso-assistant").mkdir(parents=True, exist_ok=True)
    wb.save(ROOT / f"dist/ciso-assistant/{slug}.xlsx")
    # Export the existing CISO Assistant v2 structure directly from the workbook rows.
    # This preserves the legacy URNs and parent hierarchy; validate a live import separately.
    meta = dict(ws.values); framework = dict(m.values)
    groups_def = [dict(zip(("ref_id", "name", "description"), row)) for row in list(gc.values)[1:]]
    nodes, stack = [], []
    for row in list(c.values)[1:]:
        assessable, depth, ref, name, desc, annotation, evidence, imp, groups = row
        urn = f"{framework['base_urn']}:{ref.lower()}"
        node = {"urn": urn, "assessable": bool(assessable), "depth": depth}
        if depth > 1:
            node["parent_urn"] = stack[depth - 2]
        stack = stack[:depth - 1] + [urn]
        node.update(ref_id=ref, name=name)
        if desc:
            node["description"] = desc
        if assessable:
            node.update(annotation=annotation, typical_evidence=evidence,
                        importance=imp, implementation_groups=groups.split(","))
        nodes.append(node)
    library = {k: meta[k] for k in ("urn", "locale", "ref_id", "name", "description", "copyright")}
    library.update(convert_library_version="v2-compatible project export", version=LIBRARY_VERSION, publication_date=date(2026, 12, 25), provider=meta["provider"], packager=meta["packager"])
    library["objects"] = {"frameworks": [{"urn": framework["urn"], "ref_id": framework["ref_id"],
        "name": framework["name"], "description": framework["description"],
        "implementation_groups_definition": groups_def, "requirement_nodes": nodes}]}
    (ROOT / f"dist/ciso-assistant/{slug}.yaml").write_text(
        yaml.safe_dump(library, sort_keys=False, allow_unicode=True), encoding="utf-8")


# ------------------------------------------------------------------ CSV
def build_csv(recs):
    (ROOT / "dist/csv").mkdir(parents=True, exist_ok=True)
    with open(ROOT / "dist/csv/eu-ai-act-checklist.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["ref_id", "depth", "assessable", "chapter", "section", "name", "description", "source_ref", "roles", "risk_class",
                    "focus_areas", "primary_focus", "applies_from", "applies_from_note", "importance", "typical_evidence",
                    "suggested_owner", "iso27001", "iso42001", "nist_ai_rmf", "gdpr", "note",
                    "matching_roles", "requirement_type", "review_status", "review_reasons", "application_dates", "applicability_conditions", "transition_rule_refs"])
        for r in recs:
            if not r["assessable"]:
                w.writerow([r["ref_id"], r["depth"], "", "", "", r["name"], r.get("description") or ""] + [""] * 22); continue
            mp = r["mappings"]
            w.writerow([r["ref_id"], r["depth"], "x", r["chapter"], r["section"], r["name"], r["description"], r["source_ref"],
                        "; ".join(r["roles"]), r["risk_class"], "; ".join(r["focus_areas"]), r["primary_focus"], r["applies_from"] or "",
                        r["applies_from_note"], r["importance"], " | ".join(r["typical_evidence"]), r["suggested_owner"],
                        mp.get("iso27001", ""), mp.get("iso42001", ""), mp.get("nist", ""), mp.get("gdpr", ""), r["annotation"] or "",
                        "; ".join(r["matching_roles"]), r["requirement_type"], r["review_status"], "; ".join(r["review_reasons"]),
                        json.dumps(r["application_dates"], ensure_ascii=False), applicability_text(r), "; ".join(r["transition_rule_refs"])])


# ------------------------------------------------------------------ Excel
HDR = PatternFill("solid", fgColor="1F3864"); HF = Font(bold=True, color="FFFFFF")
CHAP = PatternFill("solid", fgColor="1F3864"); SEC = PatternFill("solid", fgColor="D9E2F3")
thin = Side(style="thin", color="BFBFBF"); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
WRAP = Alignment(wrap_text=True, vertical="top")
STATUSES = ["Not started", "In progress", "Implemented", "Not applicable"]
EV_STATUS = ["Not collected", "Collected", "Reviewed", "Rejected"]
EV_TYPES = ["Policy", "Procedure", "Record/Log", "Report", "Configuration/Screenshot", "Contract", "Training record",
            "Meeting minutes", "Register", "Test result", "Other"]


def hdr(ws, row=1):
    for c in ws[row]:
        c.fill, c.font, c.border = HDR, HF, BOX
        c.alignment = Alignment(wrap_text=True, vertical="center")


# ---- Rows moved to a separate sheet (Art. 43 to 49 and Art. 72 to 86) ----
SEP_SHEET = "Conformity and Monitoring"
DATE_GAP = ("Chapter III Section 5 is not named in the amended Art. 113(3)(c), so no explicit date applies to it "
            "(Sections 1 to 3 apply 2027-12-02 or 2028-08-02). Formal date 2026-08-02. Interpretation needed.")
DATE_GAP_IX = ("Chapter IX is not named in the amended Art. 113(3)(c), so it formally applies from the general date 2026-08-02, "
               "while the high-risk requirements it monitors apply from 2027-12-02 or 2028-08-02. Interpretation needed.")
DATE_GAP_IX2 = ("Chapter IX is not named in the amended Art. 113(3)(c), so it formally applies from the general date 2026-08-02. "
                "Whether it bites before the high-risk requirements apply (2027-12-02 or 2028-08-02) is unclear. Interpretation needed.")
SEP_REASONS = {
    43: "Pre-market step that depends on Chapter III Section 2 being met first. " + DATE_GAP,
    47: "Declaration can only be signed after the Art. 43 assessment is complete. " + DATE_GAP,
    48: "CE marking follows the Art. 43 assessment and Art. 47 declaration. " + DATE_GAP,
    49: "Registration happens before market placement and only for Annex III systems. " + DATE_GAP,
    72: "Commission guidance and template are due 2027-09-02; this is not a reason to defer preparation. " + DATE_GAP_IX,
    73: "Event-driven reporting duty tied to high-risk systems on the market, with fixed 2, 10 and 15 day clocks. " + DATE_GAP_IX,
    79: "Reactive duty that starts only when an authority requests action, not a scheduled task. " + DATE_GAP_IX2,
    83: "Reactive duty that checks the Art. 47 to 49 artefacts after an authority finding. " + DATE_GAP_IX2,
    85: "Complaint route is triggered by third parties, not by a scheduled provider task. " + DATE_GAP_IX2,
    86: "Applies to specified deployer decisions based on Annex III systems; verify operative date. " + DATE_GAP_IX,
}


REF_REASONS = {
    "AIA.Art72.1": "Monitoring system covers high-risk systems in production, so it follows the high-risk dates. " + DATE_GAP_IX,
    "AIA.Art72.3": "Applies only where a sector monitoring system already exists, so it depends on the Annex I or financial sector setting. " + DATE_GAP_IX,
    "AIA.Art72.4": "Links Art. 72 to the Art. 15 security requirements, which apply from the high-risk dates. " + DATE_GAP_IX,
}


def reason_for(ref):
    return REF_REASONS.get(ref) or SEP_REASONS[art_no(ref)]


def art_no(ref):
    m = re.match(r"AIA\.Art(\d+)", ref)
    return int(m.group(1)) if m else None


def is_sep(r):
    n = art_no(r["ref_id"])
    return r["assessable"] and n is not None and (43 <= n <= 49 or 72 <= n <= 86)


def split_records(recs):
    """Split into main and separate lists. Headings follow their assessable descendants (a heading can appear in both)."""
    main, sep = [], []
    for i, r in enumerate(recs):
        if r["assessable"]:
            (sep if is_sep(r) else main).append(r); continue
        has_main = has_sep = False
        for q in recs[i + 1:]:
            if q["depth"] <= r["depth"]: break
            if q["assessable"]:
                if is_sep(q): has_sep = True
                else: has_main = True
        if has_main: main.append(r)
        if has_sep: sep.append(r)
    return main, sep


COLS = ["Ref ID", "Section", "Requirement", "Source ref", "Roles (suggested tags)", "Risk class", "Focus areas", "Primary focus",
        "Cyber (Y)", "Privacy (Y)", "Applies from", "Importance", "Suggested evidence", "Suggested owner (function)",
        "Applicable?", "Status", "Assigned owner", "Evidence location (link or path)", "Gaps and remarks", "Target date", "Last reviewed",
        "ISO/IEC 27001 (indicative)", "ISO/IEC 42001 (indicative)", "NIST AI RMF (indicative)", "GDPR (indicative)", "Notes", "Matching role tags", "Requirement type", "Review status", "Review reasons", "Applicability conditions"]
WIDTHS = [16, 26, 70, 22, 30, 18, 34, 26, 8, 8, 24, 15, 54, 18, 11, 14, 18, 32, 30, 12, 12, 22, 22, 22, 22, 50, 30, 24, 22, 26, 72]
WHY = "Why this row is on this sheet"


def write_checklist(wb, title, records, with_reason):
    ws = wb.create_sheet(title)
    cols, widths = list(COLS), list(WIDTHS)
    if with_reason:
        cols.insert(3, WHY); widths.insert(3, 60)
    L = {c: get_column_letter(i) for i, c in enumerate(cols, 1)}
    ws.append(cols); hdr(ws)
    ev, n = [], 0
    for r in records:
        if not r["assessable"]:
            ws.append([r["ref_id"], None, r["name"]] + [None] * (len(cols) - 3))
            fill = CHAP if r["depth"] == 1 else SEC
            for c in ws[ws.max_row]:
                c.fill = fill
                c.font = Font(bold=True, color="FFFFFF" if r["depth"] == 1 else "000000")
            continue
        n += 1
        mp = r["mappings"]
        row = [r["ref_id"], r["section"], f"{r['name']}: {r['description']}", r["source_ref"],
               "; ".join(ROLES[x] for x in r["roles"]), RISK[r["risk_class"]], "; ".join(FOCUS[x] for x in r["focus_areas"]),
               FOCUS[r["primary_focus"]], "Y" if "CYB" in r["focus_areas"] else None, "Y" if "PRIV" in r["focus_areas"] else None,
               r["applies_from_note"], r["importance"], "\n".join(f"- {e}" for e in r["typical_evidence"]), r["suggested_owner"],
               "Review", "Not started", None, None, None, None, None,
               mp.get("iso27001"), mp.get("iso42001"), mp.get("nist"), mp.get("gdpr"), r["annotation"], "; ".join(r["matching_roles"]), r["requirement_type"], r["review_status"],
               "; ".join(r["review_reasons"]), applicability_text(r)]
        if with_reason:
            row.insert(3, reason_for(r["ref_id"]))
        ws.append(row)
        # Allow wrapped date and applicability text to be readable on opening.
        import textwrap
        lines = max(sum(max(1, len(textwrap.wrap(part, max(8, int(w * 0.90))))) for part in str(value or "").split("\n")) for value, w in zip(row, widths))
        ws.row_dimensions[ws.max_row].height = min(390, max(38, 14 * lines + 8))
        for j, e in enumerate(r["typical_evidence"], 1):
            ev.append([f"{r['ref_id']}-E{j}", r["ref_id"], e, None, "Not collected", None, None, None])
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w
    last = ws.max_row
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment = WRAP; c.border = BOX
    ws.freeze_panes = "D2"
    ws.auto_filter.ref = f"A1:{get_column_letter(len(cols))}{last}"
    ws.row_dimensions[1].height = 32
    sc, ac = L["Status"], L["Applicable?"]
    dv = DataValidation(type="list", formula1="=Lists!$A$2:$A$5", allow_blank=True); ws.add_data_validation(dv); dv.add(f"{sc}2:{sc}{last}")
    dv2 = DataValidation(type="list", formula1='"Review,Yes,No"', allow_blank=True); ws.add_data_validation(dv2); dv2.add(f"{ac}2:{ac}{last}")
    for txt, col in [("Implemented", "C6EFCE"), ("In progress", "FFEB9C"), ("Not started", "FFC7CE"), ("Not applicable", "D9D9D9")]:
        ws.conditional_formatting.add(f"{sc}2:{sc}{last}", CellIsRule(operator="equal", formula=[f'"{txt}"'], fill=PatternFill("solid", bgColor=col)))
    q = f"'{title}'" if " " in title else title
    rng = {k: f"{q}!${L[name]}$2:${L[name]}${last}" for k, name in [("st", "Status"), ("fa", "Focus areas"), ("ra", "Roles (suggested tags)")]}
    return ws, last, ev, n, rng


def build_excel(recs):
    wb = Workbook()
    S = wb.active; S.title = "Summary"
    main_recs, sep_recs = split_records(recs)
    ws, last, ev, n1, c1 = write_checklist(wb, "Checklist", main_recs, False)
    ws2, last2, ev2, n2, c2 = write_checklist(wb, SEP_SHEET, sep_recs, True)
    ev = ev + ev2
    n = n1 + n2
    E = wb.create_sheet("Evidence Register")
    E.append(["Evidence ID", "Requirement ref", "Evidence expected", "Evidence type", "Status", "Document or link", "Owner", "Review date"]); hdr(E)
    for row in ev: E.append(row)
    for i, w in enumerate([18, 16, 70, 22, 16, 40, 18, 14], 1): E.column_dimensions[get_column_letter(i)].width = w
    el = E.max_row
    for row in E.iter_rows(min_row=2):
        for c in row: c.alignment = WRAP; c.border = BOX
    a = DataValidation(type="list", formula1="=Lists!$B$2:$B$5", allow_blank=True); E.add_data_validation(a); a.add(f"E2:E{el}")
    b = DataValidation(type="list", formula1="=Lists!$C$2:$C$12", allow_blank=True); E.add_data_validation(b); b.add(f"D2:D{el}")
    E.freeze_panes = "A2"; E.auto_filter.ref = f"A1:H{el}"

    T = wb.create_sheet("Timeline")
    T.append(["Date", "Event", "Legal basis", "Audience", "Status as of today"]); hdr(T)
    for i, (d, e, bsis, aud) in enumerate(TIMELINE, 2):
        T.append([d, e, bsis, aud, f'=IF(DATEVALUE(A{i})<=TODAY(),"Applies or passed","Upcoming")'])
    for i, w in enumerate([13, 90, 34, 26, 20], 1): T.column_dimensions[get_column_letter(i)].width = w
    for row in T.iter_rows(min_row=2):
        for c in row: c.alignment = WRAP; c.border = BOX
    T.freeze_panes = "A2"

    R = wb.create_sheet("Role Map")
    R.append(["Role code", "Suggested role tag", "Your organisation role or team (edit)"]); hdr(R)
    for k, v in ROLES.items(): R.append([k, v, None])
    R.append([None, None, None])
    R.append(["Owner function", "Suggested owner used in Checklist", "Your named owner or team (edit)"]); hdr(R, R.max_row)
    for o in sorted({r["suggested_owner"] for r in recs if r["assessable"]}): R.append([None, o, None])
    for i, w in enumerate([16, 60, 50], 1): R.column_dimensions[get_column_letter(i)].width = w
    for row in R.iter_rows(min_row=2):
        for c in row: c.alignment = WRAP

    N = wb.create_sheet("Source and Notes")
    N.column_dimensions["A"].width = 30; N.column_dimensions["B"].width = 120
    rows = [("Primary source", FW["source_title"]), ("Source URL", FW["source_url"]), ("Amended by", FW["amending_sources"][0]["title"]),
            ("Amending text URL", FW["amending_sources"][0]["url"]), ("Checklist version", VERSION),
            ("Authenticity check", SOURCE_NOTES["authenticity"]), ("Digital Omnibus on AI", SOURCE_NOTES["omnibus"]),
            ("Interpretation points", SOURCE_NOTES["interpretation"]), ("Separate sheet: why", f"The {SEP_SHEET} sheet holds Art. 43 to 49 (conformity assessment, declaration, CE marking, registration) and Art. 72 to 86 (post-market monitoring, serious incident reporting, corrective action, complaints, right to explanation). They are separated because (1) their application date is not explicit after Regulation (EU) 2026/1744: Chapter III Section 5 and Chapter IX are not named in the amended Art. 113(3)(c); (2) most are sequenced behind the high-risk requirements (Sections 1 to 3) or are triggered by events or authorities rather than planned work. Each row states its own reason. Counts on the Summary sheet include both sheets."),
            ("Rows left on main sheet", "Art. 40 and 42 (standards and presumption of conformity) are also in Chapter III Section 5 and share the date uncertainty, but sit outside the requested ranges and remain on the Checklist sheet. Art. 87 (whistleblowing) is also left there."),
            ("Mappings", FW["mappings_disclaimer"]),
            ("Roles", "Matching role tags include inherited broad roles. Select all actual roles; check applicability conditions. Use Role Map to record equivalents."),
            ("Disclaimer", FW["disclaimer"]), ("License", FW["copyright"]), (None, None),
            ("Provisions not converted to rows", "Reason")]
    for k, v in rows: N.append([k, v])
    for p, w in COVERAGE_SKIPPED: N.append([p, w])
    for row in N.iter_rows():
        for c in row: c.alignment = WRAP
        row[0].font = Font(bold=True)
    hdr(N, 14)

    L = wb.create_sheet("Lists")
    L.append(["Requirement status", "Evidence status", "Evidence type"])
    for i in range(max(len(STATUSES), len(EV_STATUS), len(EV_TYPES))):
        L.append([STATUSES[i] if i < len(STATUSES) else None, EV_STATUS[i] if i < len(EV_STATUS) else None, EV_TYPES[i] if i < len(EV_TYPES) else None])
    hdr(L)

    # Summary
    S["A1"] = FW["name"]; S["A1"].font = Font(bold=True, size=14)
    S["A2"] = f"Version {VERSION}. Source: {FW['source_url']} (amended by Regulation (EU) 2026/1744)."
    S["A4"] = f"Counts cover both checklist sheets. Review applicability before treating an item as mandatory; interpretation flags and conditional dates are recorded per row."
    S["A3"] = "Unofficial aid, not legal advice. Evidence, owners, role tags and mappings are suggestions for reviewer validation. Content licensed CC BY 4.0."
    st, st2 = c1["st"], c2["st"]
    S["A5"], S["B5"] = "Status", "Count"; hdr(S, 5)
    for i, s in enumerate(STATUSES, 6):
        S[f"A{i}"] = s; S[f"B{i}"] = f"=COUNTIF({st},A{i})+COUNTIF({st2},A{i})"
    S["A10"] = "Total assessment items"; S["B10"] = "=SUM(B6:B9)"
    S["A11"] = "Completion (excluding N/A)"; S["B11"] = "=IF(B10-B9=0,0,B8/(B10-B9))"; S["B11"].number_format = "0%"
    S["A12"] = "Evidence collected or reviewed"
    S["B12"] = (f"=IF(COUNTA('Evidence Register'!$A$2:$A${el})=0,0,(COUNTIF('Evidence Register'!$E$2:$E${el},\"Collected\")"
                f"+COUNTIF('Evidence Register'!$E$2:$E${el},\"Reviewed\"))/COUNTA('Evidence Register'!$A$2:$A${el}))")
    S["B12"].number_format = "0%"
    r0 = 15
    S[f"A{r0-1}"] = "By focus area"; S[f"A{r0-1}"].font = Font(bold=True)
    for j, h in enumerate(["Focus area", "Total", "Implemented", "In progress", "Not started", "Not applicable", "% complete"], 1):
        S.cell(row=r0, column=j, value=h)
    hdr(S, r0)
    fa, fa2 = c1["fa"], c2["fa"]
    for i, (k, v) in enumerate(FOCUS.items(), r0 + 1):
        S[f"A{i}"] = v
        S[f"B{i}"] = f'=COUNTIF({fa},"*"&A{i}&"*")+COUNTIF({fa2},"*"&A{i}&"*")'
        for col, stt in zip("CDEF", ["Implemented", "In progress", "Not started", "Not applicable"]):
            S[f"{col}{i}"] = f'=COUNTIFS({fa},"*"&$A{i}&"*",{st},"{stt}")+COUNTIFS({fa2},"*"&$A{i}&"*",{st2},"{stt}")'
        S[f"G{i}"] = f"=IF(B{i}-F{i}=0,0,C{i}/(B{i}-F{i}))"; S[f"G{i}"].number_format = "0%"
    r1 = r0 + len(FOCUS) + 3
    S[f"A{r1-1}"] = "By role tag (rows tagged with the role)"; S[f"A{r1-1}"].font = Font(bold=True)
    for j, h in enumerate(["Role", "Total", "Implemented", "In progress", "Not started", "Not applicable", "% complete"], 1):
        S.cell(row=r1, column=j, value=h)
    hdr(S, r1)
    ra, ra2 = c1["ra"], c2["ra"]
    for i, (k, v) in enumerate(ROLES.items(), r1 + 1):
        S[f"A{i}"] = v
        S[f"B{i}"] = f'=COUNTIF({ra},"*"&A{i}&"*")+COUNTIF({ra2},"*"&A{i}&"*")'
        for col, stt in zip("CDEF", ["Implemented", "In progress", "Not started", "Not applicable"]):
            S[f"{col}{i}"] = f'=COUNTIFS({ra},"*"&$A{i}&"*",{st},"{stt}")+COUNTIFS({ra2},"*"&$A{i}&"*",{st2},"{stt}")'
        S[f"G{i}"] = f"=IF(B{i}-F{i}=0,0,C{i}/(B{i}-F{i}))"; S[f"G{i}"].number_format = "0%"
    S.column_dimensions["A"].width = 52
    for col in "BCDEFG": S.column_dimensions[col].width = 15
    S.sheet_view.showGridLines = False
    for sh in wb.worksheets:
        sh.page_setup.orientation = "landscape"; sh.page_setup.fitToWidth = 1; sh.page_setup.fitToHeight = 0
        sh.sheet_properties.pageSetUpPr.fitToPage = True
    (ROOT / "dist/excel").mkdir(parents=True, exist_ok=True)
    wb.save(ROOT / "dist/excel/EU-AI-Act-Compliance-Checklist.xlsx")
    return n


def main():
    recs = build_records()
    errs = validate(recs)
    if errs:
        print("\n".join(errs)); sys.exit(1)
    write_json(recs); build_ciso(recs); build_csv(recs); n = build_excel(recs)
    heads = sum(1 for r in recs if not r["assessable"])
    print(f"OK: {n} assessable rows, {heads} headings")


if __name__ == "__main__":
    main()

