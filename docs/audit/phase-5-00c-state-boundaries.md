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

## Work再開時の全文比較（2026-12-01）

基準 develop `9b151e9cd7213bbead242a39fa9a18d191888d38`。指定SHAと取得HEAD、引き継ぎ文書のBlobとチェックポイント、mainの保全基準が一致。監査対象は下記の領域責任と特定状態。実装・実行時検証は未実施。

| 対象 | 根拠（approved_sources/transcript） | 判定と境界 |
|---|---|---|
| OWNER-001 地域の食糧現物在庫 | 0562-assistant 352–409, 851–866 / 0563-user。0564-assistant 684–688 / 0565-user。0596-assistant 68–92 / 0597-user。0542-assistant 425–442 / 0543-user | IM-03がSM-04に食糧在庫の正本責任を明示。SM-04 §51およびSM-05 §66は実体経済の在庫・加工・消費処理を規定。現時点の統合解釈は、食糧の現地保有量（DS-08 Inventory.quantity の食糧レコード）の正本をSM-04側に一元化し、SM-05は加工・消費の物資変更要求を提出すること。産業側の集計は同じ在庫から派生させる。明文間の用語差は残るため、この適用範囲と加工の境界を実装設計候補として登録する。 |
| OWNER-001 輸送中在庫 | 0542-assistant 544–565。0562-assistant 373, 405–409, 860。0598-assistant 98–118, 211以降 / 0599-user | 物流が輸送中在庫と到着を扱う。Shipment.quantity、lossQuantity、status の具体的な書き込み責任IDは未確定。積出・着荷は在庫間移転として原子的に確定し、契約締結だけでは物量を変更しない。100トン積出・5トン損失・95トン着荷を将来の試験例とする。出荷数量と残量の定義を決めてから二重控除を検証する。 |
| 土壌肥沃度 | 0548-assistant 617–636 / 0549-user。0562-assistant 193–204, 847, 858。0586-assistant 137–157, 639–643 / 0587-user。[承認記録 C-008](decisions/C-008.md) | EcosystemState.soilFertility の確定更新はSM-16に一元化。SM-04は読取りと耕作・改良の変更要求。SM-02は地理の基盤を提供。自然回復は初期候補0.01/年を一度だけ適用。単位・値域・係数の校正試験は未実施。 |
| 地下資源の実残量 | 0530-assistant 204–222 / 0531-user。0558-assistant 288–296 / 0559-user。0586-assistant 287–301, 639–643 / 0587-user。0598-assistant 13 / 0599-user | ResourceDeposit.actualReserve はSM-16の明示された動的残量責任に対応。SM-02の地理・鉱床情報および保存式、SM-05の採掘・産出処理と接続する。抽出要求を取引で確定し、地下の減少量と採掘量を一致させる。発見に伴うestimatedReserve・discoveryLevelの更新責任は別途審査。再生資源・回収材・市場在庫も別勘定。 |

将来の試験では、加工時の原料・製品・副産物・水分移動、積出・着荷の部分失敗と重複再試行、土壌回復の二重適用、過剰採掘、探査による実残量の不変を確認する。次は思想支持・宗教所属と人口の境界を原文で照合し、物流の担当IDの審査と並行して属性の意味審査を継続する。

## 思想支持人口と宗教所属人口

| 対象 | 根拠（approved_sources/transcript） | 判定と境界 |
|---|---|---|
| IdeaAdherence.supporterCount | 0538-assistant 56, 151–168, 613–615 / 0539-user。0570-assistant 238–255, 791–804 / 0571-user。0596-assistant 72–89 | DS-06が人数の正本を人口システムに明示。SM-08の「思想支持」責任は支持率・選好遷移の計算として接続し、SM-03が人数変更を確定する解釈。思想全体の支持人口はコホート側の集計。主要支持には無所属を含め、複数思想への共感を主要支持の人数に加算しない。率から整数人数への配分・同時更新順序は未設計。 |
| ReligiousAffiliation.primaryAffiliationCount | 0540-assistant 227–245 / 0541-user。0572-assistant 158–176, 768–783 / 0573-user。0596-assistant 72–89 | SM-09は信仰状態・改宗、SM-03は人口・出生・死亡・移住の担当。無所属を含む主要所属内訳は人口に一致させ、副次的信仰を加算しない。特定フィールドの唯一の書き込み担当は原文から確定できず、未解決。改宗と人口異動の同時確定を設計・検証する必要がある。 |

SM-03（0560-assistant 884–891）はコホート分割・合併時の宗教構成保存を明示し、DS-05（0536-assistant 42–54）はPopulationCohort.religiousProfileを定義する。DS-07の所属人数と同じ情報を独立に書き込む二重正本を避ける必要がある。改宗の確定担当と分割・移動時の人数更新を統合取引に載せる方式は、属性の意味審査に引き継ぐ。

SM-02（0558-assistant 750–776）は交通経路・容量と採掘等の更新周期を記述する。DS-08（0542-assistant 896–911）は地理データと物資データの正本範囲を分ける。これらの記述からShipmentの具体的な書込みモデルIDは確定できない。物流処理と現地在庫への変更要求の境界までを確認済みとする。

## 仕様登録ゲートと既存プロトタイプ

IM-10（0610-assistant 126–162, 448–449、承認0611-user）は仕様固定・登録を共通基盤の前に置く。リポジトリの既存仕様登録簿は統合文書と追跡表の完了を示しておらず、PHASE 5-01への移行条件は未達。次に、監査台帳の同名・異名候補と承認項目を対応付け、残る更新責任と係数の競合を追跡する。

基準コミットのルートはREADME.md、docs、index.html。Node.js v24.22.3で index.html のインラインスクリプト1本を抽出し、`node --check -` を実行して終了コード0。旧プロトタイプのブラウザー操作、保存復元、4.0の単体・統合・長期試験は未実施。

## 財政・決済・法的所有権の補足審査

基準 `1aaab015cfd445b12682e6606788a8e53068d4b8`。同名8群・20出現の追加精査は registry/field-semantic-review-003.json の financialContextualFollowup に記録した。

| 対象 | 照合結果 | 将来の試験・未解決事項 |
|---|---|---|
| 残高・仕訳・決済状態 | DS-09 0544-assistant 163–198、SM-06 0566-assistant 757–763、IM-04 0598-assistant 197–235。SM-06が金融台帳の領域を管理する。契約、引渡し、決済は別時点を許容し、同時に確定する部分は統合取引の対象。 | 仕訳が片側のみ確定する失敗と、同一取引の再送を試験する。残高の永続化・再構築方式と具体的な更新インターフェースは未設計。 |
| 税・予算・国債 | DS-09 0544-assistant 457–557、SM-06 0566-assistant 291–325, 745–763、SM-07 0568-assistant 446–462。政治モデルは財政政策を決定し、SM-06が実収入・支出・債務の台帳を管理する。法定税率と実際の徴収を分け、財政赤字は期間の収支、債務残高は時点の残高として扱う。 | 予算採択、課税、実徴収を区別する。減免・未収・現物納付を含め、金融残高と物資在庫への影響を試験する。各政策フィールドの直接更新先は未確定。 |
| 元本返済・貸倒 | SM-06 0566-assistant 219–221, 818–829。元本返済と貸倒は預金への効果が異なる。 | 貸倒のみで預金を減額せず、貸付資産と自己資本への効果が整合することを確認する。 |
| 法的所有権・担保 | DS-09 0544-assistant 122–142, 541–553, 1018–1033、DS-08 0542-assistant 277–294, 425–427。物理状態、所有者、運営者、保管者、担保権を独立に扱う。資産側と債券側が同じ担保権を参照する場合は二重登録を防ぐ。 | 所有権移転、引渡し、決済の順序違いと、同一資産を巡る担保順位を検証する。関係IDと正本の書き込み契約は未確定。 |

各行は対応するユーザー採用原文（0543、0545、0567、0569、0599）と照合した。試験条件は設計候補で、実行結果はまだない。

### 輸送中在庫と主要宗教所属の更新契約候補

| 境界 | 原文から確定できる役割 | 実装設計で検証する候補 |
|---|---|---|
| 輸送中の数量・損失・到着 | DS-08 0542-assistant 425–442, 544–599、SM-02 0558-assistant 487–520、SM-04 0562-assistant 851–866、IM-04 0598-assistant 98–118, 197–235。SM-02は経路を提供し、物流処理が輸送中の数量・到着を扱い、統合エンジンが移転を原子的に検証する。 | 出荷時数量、累積損失、未着数量を別の意味として追跡する。候補として、出荷時数量と損失・受領の確定履歴から未着数量を求める。契約時は在庫変化0、出荷100、損失5、着荷95、着荷後の未着0を試験条件にする。部分着荷や重複再送を含める。物流の具体的な書込モデルIDとShipment.quantityの意味は候補段階。 |
| コホートの主要宗教所属人数 | DS-05 0536-assistant 42–64、DS-07 0540-assistant 227–245、SM-03 0560-assistant 884–891、SM-09 0572-assistant 158–176, 768–783, 802–809。人口の変動・分割はSM-03、信仰状態・改宗の評価はSM-09の責任範囲。無所属を含む主要所属人数はコホート人口を保存する。 | 主要所属の人数内訳を一箇所に保存し、他方の表現は参照または集計にする。改宗は主要所属間の移転として処理する。人口100人、主要所属A60・B30・無所属10からAの5人がBに移る場合は55・35・10。そこでBの1人の死亡を確定した場合は55・34・10で総数99。改宗と人口異動の同時処理、分割・統合、無所属への移行を試験する。書込担当IDと競合時の確定順序は未確定。 |

根拠の採用原文は0537、0541、0543、0559、0561、0563、0573、0599-user。ここで示す数値例は仕様の保存条件を試すための入力候補。実行はしていない。
