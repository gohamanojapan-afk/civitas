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
