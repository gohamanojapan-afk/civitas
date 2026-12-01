"""Generate reproducible field routing and numeric-source review queues."""

import argparse
from collections import Counter
import json
from pathlib import Path
import re


AUDIT = Path(__file__).resolve().parent
REGISTRY = AUDIT / "registry"
SOURCES = AUDIT.parent / "approved_sources"

# Structure-level implementation candidates. Field overrides take precedence.
MODEL_STRUCTURES = {
    "SM-02": "Tile LandUse ResourceDeposit TransportLink",
    "SM-03": "PopulationCohort EthnicGroup Language MigrationFlow",
    "SM-05": "Industry Commodity ProductionRecipe Enterprise ProductionFacility EmploymentRelation Market",
    "SM-06": "Currency Asset FinancialAccount LedgerTransaction FinancialInstitution LoanContract CentralBank ExchangeRateObservation FiscalAccount DebtInstrument EquityInstrument",
    "SM-07": "State Government AdministrativeUnit",
    "SM-08": "Idea IdeaAdherence PoliticalOrganization Faction Legislature",
    "SM-09": "Religion Denomination ReligiousAffiliation ReligiousOrganization HolySite",
    "SM-10": "Person Family Dynasty Authority",
    "SM-11": "Union",
    "SM-12": "DiplomaticRelation Treaty IntelligenceAssessment DiplomaticIncident",
    "SM-13": "War MilitaryOrganization CivilConflict PeaceSettlement",
    "SM-14": "NonStateActor",
    "SM-15": "Knowledge KnowledgeHolding Technology ResearchInstitution Disease HealthcareFacility",
    "SM-16": "ClimateProfile EcosystemState DisasterEvent",
    "SM-17": "Culture Artifact ArtifactVersion ArtifactInstance TourismDestination TravelCohort",
    "SM-18": "HistoricalEvent Legacy HistoricalSource CollectiveMemory HistoriaVolume",
}
ENGINE_STRUCTURES = {
    "World": "DS-14 Controller",
    "ChangeRequest": "DS-14 Engine",
    "RandomState": "Random stream service",
    "WorldBranch": "DS-14 Controller",
    "Intervention": "DS-14 Engine",
    "SaveManifest": "DS-14 Storage",
    "StateDelta": "DS-14 Storage",
}
ENGINE_EVIDENCE = {
    "World": "0554:65–91,1174–1188",
    "ChangeRequest": "0554:247–260,1174–1188; 0596:68–93",
    "RandomState": "0554:364–382; 0602:30–71",
    "WorldBranch": "0554:461–483,1174–1188",
    "Intervention": "0554:542–558,1174–1188",
    "SaveManifest": "0554:629–648,1174–1188; 0604:141–181",
    "StateDelta": "0554:703–720,1174–1188; 0604:71–103",
}
DETAIL = {
    ("EcosystemState", "soilFertility"): ("SM-16", "approved_boundary", "C-008"),
    ("ResourceDeposit", "actualReserve"): ("SM-16", "source_supported_boundary", "0586:287–301,639–643"),
    ("IdeaAdherence", "supporterCount"): ("SM-03", "source_supported_boundary", "0538:613–615; 0570:791–804"),
    ("ProductionFacility", "ownerId"): ("SM-06", "design_selected_boundary", "foundation-contracts.md; 0542:277–294; 0544:122–142,1018–1033"),
    ("Asset", "ownerRelations"): ("SM-06", "source_supported_boundary", "0544:122–142,1018–1033; 0596:78"),
    ("ReligiousAffiliation", "primaryAffiliationCount"): ("SM-03", "design_selected_boundary", "foundation-contracts.md; 0560:884–891; 0572:158–176,768–783"),
    ("RandomState", "rootSeed"): ("DS-14 Controller", "reference_or_snapshot_candidate", "0554:65–79,364–376"),
    ("WorldBranch", "currentTime"): ("DS-14 Controller", "source_supported_boundary", "0554:461–478,1174–1188"),
    ("ChangeRequest", "status"): ("DS-14 Engine", "source_supported_boundary", "0554:247–260,1174–1188"),
    ("Intervention", "newValues"): ("DS-14 Engine", "commit_record_candidate", "0554:542–558,1174–1188"),
}
CONTRACT_STRUCTURES = {
    "Shipment": "SM-05",
    "RecognitionRelation": "SM-10",
}
INVENTORY_CONTRACT = {
    "ownerId": "SM-06",
    "quantity": "SM-04 for food / SM-05 for other goods",
    "reservedQuantity": "SM-04 for food / SM-05 for other goods",
}


def read_json(name):
    return json.loads((REGISTRY / name).read_text(encoding="utf-8"))


def writer_queue():
    model_by_structure = {name: owner for owner, names in MODEL_STRUCTURES.items() for name in names.split()}
    rows = [row for row in read_json("field-table-classification.json")["rows"]
            if row["classification"] == "attribute_table"]
    records = []
    for row in rows:
        struct = row["section"].lstrip("# ").split(" — ", 1)[0]
        field = row["field"]
        key = (struct, field)
        if key in DETAIL:
            writer, status, evidence = DETAIL[key]
        elif row["schema"] == "DS-01":
            writer, status, evidence = None, "entity_context_required", "0528:37–49,154–172; 0554:1174–1188"
        elif struct in ENGINE_STRUCTURES:
            writer, status, evidence = ENGINE_STRUCTURES[struct], "engine_contract_candidate", ENGINE_EVIDENCE[struct]
        elif struct in CONTRACT_STRUCTURES or struct == "Inventory":
            writer = (INVENTORY_CONTRACT.get(field, "SM-05") if struct == "Inventory"
                      else "SM-06" if struct == "Shipment" and field == "ownerId"
                      else CONTRACT_STRUCTURES[struct])
            status, evidence = "design_selected_boundary", "foundation-contracts.md"
        else:
            writer, status, evidence = model_by_structure[struct], "structure_route_candidate", "0596:68–93"
        records.append({
            "schema": row["schema"], "structure": struct, "field": field,
            "source": row["source"], "line": row["line"], "sourceBlob": row["blob"],
            "writerCandidate": writer, "status": status, "boundaryEvidence": evidence,
        })
    keys = {(item["source"], item["line"]) for item in records}
    if len(keys) != len(records) or len(records) != 936:
        raise ValueError("Writer queue coverage mismatch")
    return records


def numeric_queue():
    literal = re.compile(r"(?<![A-Za-z0-9])(?:\d+(?:[.,]\d+)*|[０-９]+)")
    family_ranges = {"SM": range(556, 591, 2), "IM": range(592, 611, 2)}
    records = []
    coverage = Counter()
    for family, sources in family_ranges.items():
        for index, number in enumerate(sources, 1):
            path = SOURCES / "transcript" / f"{number:04d}-assistant.txt"
            module = f"{family}-{index:02d}"
            coverage[module] = 0
            for line_no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                if not literal.search(line):
                    continue
                stripped = line.lstrip()
                if stripped.startswith("|"):
                    kind = "table"
                elif stripped.startswith(("#", "<", "{")):
                    kind = "heading_or_presentation"
                else:
                    kind = "prose_or_formula"
                records.append({"module": module, "path": str(path.relative_to(AUDIT.parent)),
                                "line": line_no, "kind": kind, "source": line})
                coverage[module] += 1
    if len(coverage) != 28 or any(count == 0 for count in coverage.values()):
        raise ValueError("Numeric queue source coverage mismatch")
    return records, coverage


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--queue", choices=("writers", "numeric"))
    args = parser.parse_args()
    writers = writer_queue()
    numbers, coverage = numeric_queue()
    if args.queue == "writers":
        result = writers
    elif args.queue == "numeric":
        result = numbers
    else:
        result = {
            "writerFields": len(writers),
            "writerStatuses": dict(Counter(row["status"] for row in writers)),
            "numericSourceDocuments": len(coverage),
            "numericCandidateLines": len(numbers),
            "numericLineKinds": dict(Counter(row["kind"] for row in numbers)),
        }
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
