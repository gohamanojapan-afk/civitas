# PHASE 5-00C — logistics and ownership follow-up

C-008 approved and recorded in decisions/C-008.md.

A-001: DS-08 (0542-assistant lines 425–427, 544–565) defines shipment stock, owner, loss and status; SM-04 (0562-assistant lines 373,405–407,860,917) requires separate transit inventory and conservation; IM-04 (0598-assistant lines 116–118) explicitly gives 100 tonnes dispatched, 5 lost, 95 delivered. No missing shipment schema identified in these excerpts. Concrete single writer for shipment quantities remains unresolved. Proposal: commodity owner SM04 for food, SM05 for other goods, logistics submits transfer/loss requests; shared shipment record must have one writer per field. Not approved yet.

A-002: DS-09 (0544-assistant lines 122–133,1030) separates physical existence, legal ownership, use, income, collateral and market price, assigns financial ledger/ownership/debt to DS-09. DS-08 (0542-assistant lines 425–427,784) separates title and movement. Consistent with SM05 physical equipment and SM06 financial ledger; propose SM06 sole writer for legal ownership relations, SM05 physical equipment. Field-level mapping still pending.

IM-07 region statistics 25 years (0604-assistant line 112) is within IM-02 10–50 year range; no numerical conflict identified. Full remote hashes, CSV upload, exhaustive parameter registry and semantic review pending. No implementation tests or source changes.
