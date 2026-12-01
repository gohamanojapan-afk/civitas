# PHASE 5-00C — state boundary audit
Sources: docs/approved_sources/transcript/0560,0562,0564,0566,0580,0584,0586,0596,0598-assistant.txt.
| ID | State | Owner / proposed boundary | Dependency | Status |
|---|---|---|---|---|
| A-001 | Food stock | SM04 per IM03; SM05 processing proposes atomic input/output; transit ledger owner unresolved | SM02/05/06 | boundary candidate |
| A-002 | Physical equipment / financial claims | SM05 physical; SM06 financial ledger; title registry field unresolved | SM07 | partial alignment |
| A-003 | Birth/death/population | SM03; SM10/13/15/16 submit requests | scheduler IM02 | event identity and competing hazards test pending |
| A-004 | Land area / soil fertility | SM02 area; SM16 dynamic soil proposed single owner; SM04 reads and proposes cultivation effects | SM04/16 | C-008 |
| A-005 | Variable registry | IM03 requires owner per state variable | IM04 atomic transactions | partial table only |
## C-008 confirmed numerical discrepancy
SM04 section 8: dF/dt=r(1-F)+I_soil-D_cultivation-D_erosion; provisional r=0.02/year (section 52).
SM16 section 8: dF/dt=r(1-F)+I-D; provisional r=0.01/year. Both describe soil fertility natural recovery. Recommend SM16 sole update owner, SM04 reads and proposes effects, one shared coefficient initially 0.01/year subject to user approval and calibration. No source changed.
## Parameter classification
SM01 defines FIXED, PROVISIONAL, CALIBRATED, VALIDATED, EXPERIMENTAL. No calibration or validation run performed. Extracted explicit initial-candidate tables SM02–18; not exhaustive of embedded weights or IM parameters. Examples: fixed secularization 0, six original lineages, three failed liberation wars; provisional population 5m, revolution support 66.7% reference only, road alpha .15 beta 4, capital/labor exponents .35/.65, policy coefficients .5/.5, forest recovery .03/year. C-001 approved initial checkpoint 250 years adaptive. C-008 unresolved. Full registry, remote hashes, CSV upload, semantic audit pending. No implementation or main changes.
