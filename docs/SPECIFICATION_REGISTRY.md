# CIVITAS IV — Specification registry

2026-11-30: PHASE 1–4 approved by user; PHASE 5 initiated.

Status: PHASE 5-00C. The [manifest](approved_sources/manifest.json) identifies the recovered transcript. The fixed-commit audit verified 154 transcript hashes, 42 DS/SM/IM approval copies and six supplemental copies. Historical coverage, semantic consistency and permanent requirement-to-test traceability are still under review. The table tracks consolidated specification deliverables.

| Document | Scope | Registration |
|---|---|---|
| MASTER_SPECIFICATION.md | SPEC 01–20 including supplements | Pending source recovery |
| INTEGRATION_RULES.md | Integration principles and IR01–09 | Pending source recovery |
| DATA_SCHEMA.md | MD01–18 and DS01–14 | Pending source recovery |
| SIMULATION_MODEL.md | SM01–18 | Pending source recovery |
| IMPLEMENTATION_DESIGN.md | IM01–10 | Pending source recovery |
| PARAMETERS.json | Approved and provisional parameters | Pending verification |
| VALIDATION.md | Tests and evidence | Not executed |

## Development rules
- main remains the existing public version; develop is the CIVITAS IV integration branch.
- No approved requirement may be silently removed or replaced by a summary.
- Track permanent requirement IDs, source text, dependencies, implementation and test evidence.
- Distinguish approval, design, implementation, unit test, integration test and long-term validation.
- Preserve deterministic history, resource accounting, permanent archives and six original civilization lineages.
- No claims of passing tests without execution evidence.

## Next gate
Recover full approved source texts, resolve conflicts explicitly, register and verify documents before foundation implementation. No engine changes in this commit.

## 承認項目から原文への照合

基準コミット `06e998dac26d192330e2af27e2dd0023acd2d417`。DS 610、SM 1,767、IM 1,375の計3,752項目を、42件のユーザー承認原文に記載された件数・順序と照合した。設計原文では名称と説明の対で2,377項目、承認項目の文言で1,375項目が一致した。既存の承認台帳6ファイルを入力とし、`python3 docs/audit/verify_approval_trace.py --locations` で各項目の承認・設計出典の行番号を出力できる。表中の項目番号は監査台帳の承認順に由来する。恒久IDの確定、仕様間の意味的整合、実装の適合性は別途審査する。

## 共通基盤と保存則の試験対応

以下は実装前の試験設計。全項目の実行状態は未実施。

| 対象 | 承認項目 | 実行時に確認する条件 |
|---|---|---|
| 主体IDと参照 | DS-01-002 | 世界・分岐・主体種別を識別でき、保存復元後も既存主体への参照が保たれる。 |
| 共通内部時間 | IM-02-001、IM-02-002、IM-02-003 | モデルが整数日を共有し、360日暦の年境界で更新を重複または脱落させない。 |
| 変更要求と取引 | DS-01-013、DS-14-011、IM-03-010、IM-03-026、IM-04-003、IM-04-091 | 正本への変更権限を検証し、同一要求・取引の再送を一度だけ反映する。取引が失敗した場合は部分反映を残さない。 |
| 乱数と保存 | IM-06-003、IM-07-036、[C-001](audit/decisions/C-001.md) | 同じ世界シードと入力で再現できる。途中の完全保存から再開しても確定結果が一致する。適応型の初期値は250シミュレーション年。 |
| 人口 | IM-04-011、SM-03-001、SM-10-003、SM-13-019 | 世界人口の差分は出生数から死亡数を差し引いた値と一致する。移動中人口、コホートから個別化した人物、動員兵を重複計上しない。 |
| 食糧と物流 | SM-04-021、IM-04-055、IM-04-056 | 100トンの積出・5トンの輸送損失・95トンの着荷を正しく扱う。契約成立だけでは物量が変化しない。 |
| 土壌肥沃度 | SM-04-008、SM-16-018、[C-008](audit/decisions/C-008.md) | 耕作・改良を変更要求として処理し、自然回復を同一期間に一度だけ適用する。 |
| 地下資源 | IM-04-028、SM-16-044 | 採掘による地下残量の減少が採掘量に一致する。探査で確認量が変わっても地下の実残量は変わらない。 |

対象外の正式仕様・統合原則・MDについても、承認範囲と原文出典を結び付ける。特に、仕様の競合解決と属性ごとの唯一の更新責任を確認してから共通基盤の実装ゲートを再判定する。

## 正式仕様01–20・統合原則・共通規則の原文索引

設計原文には例示や未採用の選択肢が含まれる。適用範囲は対応ユーザー原文と照合する。以下は資料単位の索引であり、各項目の恒久IDや意味的整合の判定は未完了。

| 範囲 | 設計原文 | ユーザー原文 | 適用範囲の注記 |
|---|---|---|---|
| 01 世界地理・土地構造 | [0451](approved_sources/transcript/0451-assistant.txt), [0455](approved_sources/transcript/0455-assistant.txt) | [0452](approved_sources/transcript/0452-user.txt), [0456](approved_sources/transcript/0456-user.txt) | 0451は初回選択の背景。0455・0456で詳細を確定。 |
| 02 原初六都市国家 | [0457](approved_sources/transcript/0457-assistant.txt) | [0458](approved_sources/transcript/0458-user.txt) |  |
| 03 国家形成 | [0459](approved_sources/transcript/0459-assistant.txt) | [0460](approved_sources/transcript/0460-user.txt) |  |
| 04 都市・州・辺境 | [0461](approved_sources/transcript/0461-assistant.txt) | [0462](approved_sources/transcript/0462-user.txt) |  |
| 05 政治思想・制度 | [0465](approved_sources/transcript/0465-assistant.txt), [0467](approved_sources/transcript/0467-assistant.txt) | [0466](approved_sources/transcript/0466-user.txt), [0468](approved_sources/transcript/0468-user.txt) | 0463は改訂前の背景。0466・0468の選択を優先。 |
| 06 社会階級・政党・議会 | [0469](approved_sources/transcript/0469-assistant.txt) | [0470](approved_sources/transcript/0470-user.txt) |  |
| 07 王朝・継承・官位 | [0471](approved_sources/transcript/0471-assistant.txt) | [0472](approved_sources/transcript/0472-user.txt) |  |
| 08 権威・任命権 | [0473](approved_sources/transcript/0473-assistant.txt) | [0474](approved_sources/transcript/0474-user.txt) |  |
| 09 宗教・宗派・思想 | [0477](approved_sources/transcript/0477-assistant.txt), [0479](approved_sources/transcript/0479-assistant.txt) | [0478](approved_sources/transcript/0478-user.txt), [0480](approved_sources/transcript/0480-user.txt) | 0475は統合前の提案。09-Bと統合版を参照。 |
| 10 外交 | [0481](approved_sources/transcript/0481-assistant.txt) | [0482](approved_sources/transcript/0482-user.txt) |  |
| 11 戦争・内戦 | [0483](approved_sources/transcript/0483-assistant.txt) | [0484](approved_sources/transcript/0484-user.txt) |  |
| 12 国家統合・帰属・法的身分 | [0485](approved_sources/transcript/0485-assistant.txt), [0487](approved_sources/transcript/0487-assistant.txt), [0489](approved_sources/transcript/0489-assistant.txt), [0491](approved_sources/transcript/0491-assistant.txt) | [0490](approved_sources/transcript/0490-user.txt), [0492](approved_sources/transcript/0492-user.txt) | 0492の統合選択を参照。先行提案を一括採用扱いしない。 |
| 13 国家分裂・独立 | [0493](approved_sources/transcript/0493-assistant.txt) | [0494](approved_sources/transcript/0494-user.txt) |  |
| 14 都市陥落・亡命・文化遺産 | [0495](approved_sources/transcript/0495-assistant.txt), [0497](approved_sources/transcript/0497-assistant.txt), [0499](approved_sources/transcript/0499-assistant.txt) | [0498](approved_sources/transcript/0498-user.txt), [0500](approved_sources/transcript/0500-user.txt) | 0500は14-A全20、14-B全13と統合追加仕様を採用。 |
| 15 人口・移住・旅行 | [0501](approved_sources/transcript/0501-assistant.txt), [0503](approved_sources/transcript/0503-assistant.txt) | [0502](approved_sources/transcript/0502-user.txt), [0504](approved_sources/transcript/0504-user.txt) | 0504は15-A全22、15-B全14を確定。 |
| 16 食糧・産業・金融 | [0505](approved_sources/transcript/0505-assistant.txt) | [0506](approved_sources/transcript/0506-user.txt) |  |
| 17 辺境・介入・資源権益 | [0507](approved_sources/transcript/0507-assistant.txt), [0509](approved_sources/transcript/0509-assistant.txt) | [0508](approved_sources/transcript/0508-user.txt), [0510](approved_sources/transcript/0510-user.txt) | 0510は17-A全23、17-B全12を確定。 |
| 18 技術・疫病・気候 | [0511](approved_sources/transcript/0511-assistant.txt) | [0512](approved_sources/transcript/0512-user.txt) |  |
| 19 画面・地図・介入 | [0513](approved_sources/transcript/0513-assistant.txt) | [0514](approved_sources/transcript/0514-user.txt) |  |
| 20 歴史保存・表示 | [0515](approved_sources/transcript/0515-assistant.txt) | [0516](approved_sources/transcript/0516-user.txt) |  |
| 統合基本原則 | [0518](approved_sources/transcript/0518-assistant.txt) | [0519](approved_sources/transcript/0519-user.txt) | |
| IR-01〜09 | [0522](approved_sources/transcript/0522-assistant.txt) | [0523](approved_sources/transcript/0523-user.txt) | |
| MD-01〜18 | [0526](approved_sources/transcript/0526-assistant.txt) | [0527](approved_sources/transcript/0527-user.txt) | |

共通規則は同じ検証スクリプトで、統合基本原則13件、IR 9件、MD 18件の計40件について、設計原文に定義された文言・順序と、ユーザー原文の採用宣言を照合した。補助コピー PRINCIPLES.txt、IR.txt、MD.txt も対応するユーザー原文と一致した。正式仕様01–20は上記の原文索引までを確認済みで、個別項目の照合は継続する。

## 現在の進捗（2026-12-01）

| 測定対象 | 確認数 | 割合 |
|---|---:|---:|
| PHASE完了 | 4 / 7 | 57.1% |
| マニフェスト原文のハッシュ照合 | 154 / 154 | 100% |
| DS・SM・IMの承認項目の原文対応 | 3,752 / 3,752 | 100% |
| 正式仕様の採用記録を設計原文と照合した章 | 20 / 20 | 100% |
| 同名フィールド群の追加精査 | 120 / 120 | 100% |
| 異名フィールド候補の照合 | 99 / 99 | 100% |
| 4.0数理モデルの実装着手 | 18 / 18 | 100% |
| 4.0数理モデルの実装完了 | 0 / 18 | 0% |
| 4.0実行時試験の完了区分 | 0 / 8 | 0% |

PHASE 1〜4は承認済み。PHASE 5は仕様監査中、PHASE 6は長期検証、PHASE 7は公開。PHASE完了率は工程数で計算する。各指標の分母は異なり、工数ベースの全体完成率は未算定。

正式仕様05・09・12・14・15・17の承認を照合。改訂版・統合版・追加版の明示選択96項目、統合追加11項目が設計原文と一致し、12・14・15・17のグループ単位の採用件数も一致した。グループの件数照合のみで、各構成項目の意味的整合やモデルへの実装適合は判定しない。残る14章の明示選択230項目も一致し、20章で計326項目を照合した。次は属性の更新責任・意味の重複と組込み係数の審査を進め、共通基盤への移行条件を再確認する。

同名フィールド追加精査では、既存の14群に残り106群を加え、120群・340出現すべてに原文根拠と判断を記録した。同盟関係、国際組織加盟、条約締約、参戦、和平交渉への参加を独立に追跡する。異名で同一の意味を持つ候補、属性の書き込み担当、継承や集計に関する実装上の未確定事項は引き続き審査する。[追加精査台帳](audit/registry/field-semantic-review-004.json)

異名フィールドは936属性を走査し、同一説明29群、名前の語幹一致58群、既知の境界事例12群の計99件に判断を記録した。抽出条件間で同じ属性が重なる場合がある。割合の分母はこの候補台帳の99件であり、任意の語彙による意味的重複は検出条件に含まれない。個別の書き込み担当と統合可否は引き続き審査する。[異名候補台帳](audit/registry/field-semantic-review-005.json)

### 書き込み責任・埋め込み係数の審査

| 測定対象 | 確認数 | 割合 |
|---|---:|---:|
| 担当候補・未確定理由を付けた属性 | 936 / 936 | 100% |
| 承認または原文が個別の責任を裏付ける属性（今回の台帳） | 6 / 936 | 0.6% |
| 数値候補を抽出したSM・IM原文 | 28 / 28 | 100% |

[再現スクリプト](audit/build_foundation_review.py)で候補を出力できる。抽出した5,443行には例示・章番号・図表用入力が含まれるため、意味審査済み係数の分母は未確定。[共通基盤の審査記録](audit/phase-5-00c-cross-model.md)に、暦、保存間隔、書き込み契約の候補と実装着手条件の残件を記録した。

優先境界の37属性について実装上の更新経路を設計決定した。承認・原文明示の裏付けがある6属性とは別計上。共通基盤の更新契約と保存契約を文書化し、受け入れ条件を定義した。既存の係数表175行は分類済み。数式・本文中の埋め込み値の全件意味審査と共通基盤の試験は未実施。[更新・保存契約](audit/foundation-contracts.md) · [係数台帳](audit/registry/parameter-review.json)

追加審査で書き込み契約・個別境界は218 / 936属性（23.3%）に達した。内訳はDS-01の文脈依存契約20、DS-14の設計契約71、設計で決定した優先境界・土地と移動・コホート121、承認・原文明示6。残り718は構造単位候補。埋め込み値は基盤とGENESISの25件を追加審査し、単位・適用範囲・例示の除外規則を係数台帳に記録した。

SM-01の独立計算4項目を部分実装し、対象の単体試験7件に合格した。モデル全体および4.0統合は未完了。既存ゲームでは、年送り時の外交記憶減衰をSM-01の共通計算に接続し、Node VMの統合試験1件に合格した。[実装と検証の記録](audit/sm01-implementation.md)

2026-12-02の追加審査で、記録上の書き込み先の割り当てを936 / 936属性（100%）に更新した。過去の構造単位候補は記録先の契約へ置き換えた。実際の更新権限の強制と状態遷移は実装時の検証対象。埋め込み値の重点審査は計36件。原文から機械抽出した5,443行のうち、195行は図の形状指定のみとして除外し、5,248行は機械的な除外を行わず保持した。抽出行数は係数件数と異なるため、全係数審査の完了率は未算定。

SM-02〜18にも承認原文に対応した独立計算を追加し、SM-01と合わせて全18モデルに実装着手した。世界統合と完全実装は引き続き未完了。既存・追加の試験16件を実行した。[全モデルの実装範囲](audit/model-entrypoints.md)

承認済みSM項目1,767件のうち、30項目に計算コードの対応を登録した。30件には部分実装を含む。`python3 docs/audit/model_implementation_coverage.py --rows`で各項目の出典と状態を再現できる。追加実装を含む24件の試験は合格。今回扱った埋め込み数値・入力8件を係数台帳に登録した。

保存則の部分実装を追加した。SM-04の食糧収支を含め、承認済みSM要件1,767件のうち計算コードの対応を登録した項目は31件。人口・食糧・地下資源・金融のメモリー内取引を試験し、全29件が合格した。埋め込み数値の審査は、保存則・式の構造・例示を区別した11件を追加した。[保存則の実装・検証](audit/conservation-implementation.md)

10%の目標は1,767件中177件。今回、計算コードとの対応は43件、独立計算として実装と試験を確認した項目は7件。部分計算は完了数から除く。試験34件が合格。[10%目標と実装範囲](audit/model-entrypoints.md)
