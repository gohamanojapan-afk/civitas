"""Check audit ID-to-source alignment for the DS/SM/IM approvals."""

import argparse
from collections import Counter
import json
from pathlib import Path
import re


AUDIT = Path(__file__).resolve().parent
SOURCES = AUDIT.parent / "approved_sources"
EXPECTED = {"DS": range(1, 15), "SM": range(1, 19), "IM": range(1, 11)}
ADOPTED_COUNT = re.compile(r"全(\d+)項目を採用")
COMMON_RULES = (
    ("principles", "PRINCIPLES.txt", 518, 519, "principles", 13),
    ("IR", "IR.txt", 522, 523, "rules", 9),
    ("MD", "MD.txt", 526, 527, "rules", 18),
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def design_location(design, item_text, audit_id):
    label, separator, value = item_text.partition("=")
    if separator:
        pair = rf'"{re.escape(label)}"\s*,\s*"{re.escape(value)}"'
        match = re.search(pair, design)
        if match:
            return "label_value_pair", design.count("\n", 0, match.start()) + 1

    offset = design.find(item_text)
    require(offset >= 0, f"{audit_id}: design text not found")
    return "literal", design.count("\n", 0, offset) + 1


def verify_row(row):
    module = row["id"]
    approval = (SOURCES / row["approvalSource"]).read_text(encoding="utf-8")
    design = (SOURCES / row["designSource"]).read_text(encoding="utf-8")
    adopted = ADOPTED_COUNT.findall(approval)
    require(adopted == [str(len(row["items"]))], f"{module}: approval count mismatch")
    cursor = 0
    for ordinal, item in enumerate(row["items"], 1):
        audit_id = f"{module}-{ordinal:03d}"
        require(ordinal == item["ordinal"], f"{audit_id}: ordinal mismatch")
        fragment = item["text"]
        offset = approval.find(fragment, cursor)
        require(offset >= 0, f"{audit_id}: approval fragment missing or out of order")
        require(offset < approval.index("全" + adopted[0] + "項目を採用"),
                f"{audit_id}: approval fragment after adoption declaration")
        cursor = offset + len(fragment)
        wording = fragment.split(f"{module}：", 1)[-1] if ordinal == 1 else fragment
        wording = wording.split("。全", 1)[0].strip()
        kind, design_line = design_location(design, wording, audit_id)
        yield {
            "auditId": audit_id,
            "approvalSource": row["approvalSource"],
            "approvalLine": approval.count("\n", 0, offset) + 1,
            "designSource": row["designSource"],
            "designLine": design_line,
            "match": kind,
        }



def verify_common_rules():
    counts = {}
    for family, copy_name, design_id, approval_id, variable, count in COMMON_RULES:
        design = (SOURCES / "transcript" / f"{design_id:04d}-assistant.txt").read_text(encoding="utf-8")
        approval = (SOURCES / "transcript" / f"{approval_id:04d}-user.txt").read_text(encoding="utf-8")
        match = re.search(rf"const {variable}=(\[.*?\])(?=\}}|\n)", design)
        require(match is not None, f"{family}: missing design list")
        design_rules = json.loads(match.group(1))
        require(len(design_rules) == count, f"{family}: design count mismatch")
        require((SOURCES / copy_name).read_text(encoding="utf-8") == approval,
                f"{family}: approval copy mismatch")
        approved_list = approval.split("：", 1)[1].split("。全", 1)[0]
        if family == "principles":
            expected = "、".join(f"{rule}=採用" for rule in design_rules)
            declaration = f"全{count}原則を採用"
        else:
            expected = "、".join(f"{key} {label}={text}" for key, label, text in design_rules)
            declaration = f"全{count}規則を採用"
        require(approved_list == expected and declaration in approval,
                f"{family}: wording, order or adoption declaration mismatch")
        counts[family] = count
    return counts

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--locations", action="store_true", help="include per-item source locations")
    args = parser.parse_args()
    expected = {f"{kind}-{n:02d}" for kind, numbers in EXPECTED.items() for n in numbers}
    modules = set()
    records = []
    for path in sorted((AUDIT / "registry").glob("approvals-*.json")):
        for row in json.loads(path.read_text(encoding="utf-8"))["rows"]:
            module = row["id"]
            require(module not in modules, f"{module}: duplicated module")
            modules.add(module)
            records.extend(verify_row(row))
    require(modules == expected, f"Missing or unexpected modules: {sorted(modules ^ expected)}")
    summary = {
        "modules": len(modules),
        "items": len(records),
        "itemsByFamily": dict(Counter(record["auditId"].split("-")[0] for record in records)),
        "matches": dict(Counter(record["match"] for record in records)),
        "commonRules": verify_common_rules(),
    }
    if args.locations:
        summary["locations"] = records
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
