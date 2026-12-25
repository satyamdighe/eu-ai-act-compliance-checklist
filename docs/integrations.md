# Integration and build

## CISO Assistant

Download the v2-compatible YAML from the repository and upload it through the CISO Assistant library import page. For an assessment, select the implementation groups relevant to each role and focus area (for example `role_DEP`, `focus_CYB` and `focus_PRIV`). Broad role candidates are inherited; review scope and any overlapping implementation groups in your installed version. Do not infer non-applicability from missing tags alone.

The library uses stable requirement URNs and IDs and integer library version 1. If you imported an earlier build also labelled v1.0.0, back up any assessment data and reconcile it in a non-production instance before replacing the library; the version number alone cannot distinguish those builds. The XLSX and YAML are built from the same source; a live import has not been verified for this version.

## JSON and CSV

JSON schema 1.0 includes `matching_roles`, requirement type, review fields, structured dates and applicability conditions. CSV carries these fields too, with application dates encoded as JSON. Existing IDs and columns are retained; `applies_from` may now be null/empty, deliberately, for multi-date, uncertain or planning cases. Use the structured dates and check conditions. See [applicability](applicability.md).

## Rebuilding

From the repository root:

```bash
python -m pip install -r requirements.txt
python src/build.py
python -m unittest discover -s tests
```

The source data in `src/p1.py` through `src/p5.py`, taxonomy in `src/core.py` and applicability metadata in `src/applicability.py` generate the neutral JSON and schema, CSV, both Excel workbooks and CISO Assistant YAML. Do not hand-edit generated outputs. The generator writes the v2-compatible YAML structure directly; it is not a substitute for upstream import or converter testing. Confirm all outputs before distributing them.
