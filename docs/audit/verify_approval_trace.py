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


def transcript(number, role):
    return (SOURCES / "transcript" / f"{number:04d}-{role}.txt").read_text(encoding="utf-8")


def choice_list(number, variable):
    design = transcript(number, "assistant")
    match = re.search(rf"const {variable}=(\[.*\])\}}", design)
    require(match is not None, f"{number}: missing {variable}")
    # The transcript arrays use JSON values with bare keys in legacy UI objects.
    return json.loads(re.sub(r'([{,])(n|o|q):', r'\1"\2":', match.group(1)))


def verify_specific_choices(choices, user):
    remaining = transcript(user, "user").split("：", 1)[1].split("。", 1)[0]
    for choice in choices:
        label, options = (choice["n"], choice["o"]) if isinstance(choice, dict) else (choice[0], choice[1:])
        matches = []
        for option in options:
            candidate = f"{label}={option}"
            if remaining == candidate or remaining.startswith(candidate + "、"):
                matches.append(candidate)
        require(bool(matches), f"{user}: invalid selection for {label}")
        remaining = remaining[len(max(matches, key=len)):].removeprefix("、")
    require(not remaining, f"{user}: unaccounted selection text")
    return len(choices)


def verify_standalone_specs():
    arrays = (469, 471, 473, 481, 483, 493, 505, 511, 513, 515)
    selections = sum(verify_specific_choices(choice_list(design, "qs"), design + 1) for design in arrays)

    for design, user in ((451, 452), (455, 456), (457, 458), (459, 460), (461, 462)):
        template, = [line for line in transcript(design, "assistant").splitlines()
                     if "GenUI.issueNewTurn" in line and "選択：" in line]
        choices = []
        for label, options in re.findall(r'"(?:[^"：]*[：、])?([^"：、=]+)="\+\(\{([^}]+)\}', template):
            choices.append([label, *re.findall(r':"([^"]*)"', options)])
        require(bool(choices), f"{design}: selection template is empty")
        selections += verify_specific_choices(choices, user)
    return {"sections": [1, 2, 3, 4, 6, 7, 8, 10, 11, 13, 16, 18, 19, 20],
            "explicitSelectionsMatched": selections}


def verify_integrated_specs():
    pairs = (
        (465, 466, "questions"), (467, 468, "qs"),
        (477, 478, "qs"), (479, 480, "qs"),
        (489, 490, "qs"), (497, 498, "qs"),
        (503, 504, "qs"), (509, 510, "qs"),
    )
    selections = sum(
        verify_specific_choices(choice_list(design, variable), user)
        for design, user, variable in pairs
    )

    groups = choice_list(491, "groups")
    extra_12 = choice_list(491, "extra")
    expected = "、".join(f"{group['n']}=全{len(group['q'])}項目採用" for group in groups)
    approval_12 = transcript(492, "user")
    require(approval_12.split("：", 1)[1].split("。", 1)[0] == expected, "12: group count mismatch")

    groups_14 = choice_list(499, "groups")
    extra_14 = choice_list(499, "extra")
    approval_14 = transcript(500, "user")
    require(approval_14.split("：", 1)[1].split("。", 1)[0] ==
            "、".join(f"{group}=全項目採用" for group in groups_14), "14: group adoption mismatch")
    for approval, additions in ((approval_12, extra_12), (approval_14, extra_14)):
        approved = approval.split("統合追加仕様：", 1)[1].split("。", 1)[0]
        require(approved == "、".join(f"{item}=採用" for item in additions), "Integrated additions mismatch")

    for number, approval, first, second in ((14, 500, 495, 497), (15, 504, 501, 503), (17, 510, 507, 509)):
        wording = transcript(approval, "user")
        for letter, design in (("A", first), ("B", second)):
            count = len(choice_list(design, "qs"))
            pattern = rf"{number}-{letter}[^。]{{0,80}}全{count}項目"
            require(re.search(pattern, wording), f"{number}-{letter}: adoption count mismatch")
    return {
        "sections": [5, 9, 12, 14, 15, 17],
        "explicitSelectionsMatched": selections,
        "integrationAdditionsMatched": len(extra_12) + len(extra_14),
        "groupCountsVerifiedSections": [12, 14, 15, 17],
    }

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
        "integratedSpecifications": verify_integrated_specs(),
        "standaloneSpecifications": verify_standalone_specs(),
    }
    if args.locations:
        summary["locations"] = records
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
