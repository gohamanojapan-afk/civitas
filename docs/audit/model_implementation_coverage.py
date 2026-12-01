"""Report model implementation evidence against all approved SM items."""

import argparse
import json
from pathlib import Path
import re

AUDIT = Path(__file__).resolve().parent
ROOT = AUDIT.parent.parent
REGISTRY = AUDIT / "registry"


def report(include_rows):
    evidence_list = json.loads((REGISTRY / "model-implementation-evidence.json").read_text())
    evidence = {row["requirement"]: row for row in evidence_list}
    if len(evidence) != len(evidence_list):
        raise ValueError("Repeated implementation evidence")
    records = []
    for path in sorted(REGISTRY.glob("approvals-sm*.json")):
        for model in json.loads(path.read_text())["rows"]:
            for item in model["items"]:
                key = f"{model['id']}-{item['ordinal']:03d}"
                record = {
                    "requirement": key,
                    "approval": model["approvalSource"],
                    "design": model["designSource"],
                    "status": "no_implementation_evidence_registered",
                }
                if key in evidence:
                    item_evidence = evidence.pop(key)
                    module = ROOT / item_evidence["implementation"]
                    if not re.search(r"\bexport function " + re.escape(item_evidence["symbol"]) + r"\(", module.read_text()):
                        raise ValueError(f"{key}: missing implementation")
                    design = ROOT / "docs" / "approved_sources" / model["designSource"]
                    if not 1 <= item_evidence["designLine"] <= len(design.read_text().splitlines()):
                        raise ValueError(f"{key}: invalid design line")
                    record.update(item_evidence, status="calculation_evidence_registered")
                records.append(record)
    if evidence or len({record["requirement"] for record in records}) != len(records):
        raise ValueError("Requirement and evidence keys are inconsistent")
    result = {
        "approvedItems": len(records),
        "independentlyTestedStandaloneItems": sum(
            record.get("verificationScope") == "standalone_calculation" for record in records
        ),
        "itemsWithCalculationEvidence": sum(
            record["status"] == "calculation_evidence_registered" for record in records
        ),
    }
    if include_rows:
        result["requirements"] = records
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", action="store_true", help="include individual requirement records")
    print(json.dumps(report(parser.parse_args().rows), ensure_ascii=False, indent=2))
