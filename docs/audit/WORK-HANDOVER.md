# CIVITAS 4.0 — Work引き継ぎ（2026-12-01）
状態: PAUSED_FOR_WORK。通常PHASE進行停止。再開はユーザーがWorkで明示指示した時のみ。
対象: gohamanojapan-afk/civitas / develop。中断基準 6ca3749ed64bea5873aac2a5427eadadd70f204b。main保全基準 534d5fe0919ea25c854e64ad8f42a44dd50916d0。
まず本書、WORK-INSTRUCTIONS.md、WORK-CHECKPOINT.json、AUTONOMOUS-CONTINUATION.mdを読む。古いチェックポイントより本書を優先する。

## 目的と設計思想
自律的に歴史を生成し観測できる文明シミュレーション。歴史的な国家・宗教・思想・経済・技術・文化の興亡を、固定イベント脚本ではなく相互作用から創発させる。神視点の観測、歴史・人物・国家の追跡、保存・復元・再現性を重視。過去の初期プロトタイプの9×9/20×20等を現行正式仕様と混同しない。IM-10のGENESISは地球地理、約3000陸地タイル、500万人、原初六文明。原初六文明の永久系譜、主体の独立性、永久ID、国家滅亡時の所属主体自動消去禁止、関係の有効期間、因果と歴史解釈の分離、HOT/WARM/COLD/CACHE、世界状態・歴史・統計の分割保存、描画・計算・保存分離は重要。MD-01〜18の採用原文は0527-user.txt。初期プロトタイプの要望（政治体制循環、宗教多様性、交易・戦争、都市化、移住、疫病、王朝継承、世界大戦、歴史Wiki、長期係数探索）は背景であり、承認原文との照合なしに新仕様としない。

## 正本と索引
docs/approved_sources/manifest.json: active branch messages 451–611の154原文。transcript/以下のファイルを列挙。assistant提案は自動承認ではない。対応user採用記録を必ず読む。正式仕様・統合原則は前半の原文、MDは0526/0527、DS-01〜14は0528〜0554の偶数assistantと直後user、SM-01〜18は0556〜0590、IM-01〜10は0592〜0610、最終0611-userはIM-10全203項目採用とPHASE4完了・PHASE5移行を明示。承認コピー42件と補助資料は既存リポジトリ内を列挙して位置・内容を確認すること。過去報告の3752項目・198ファイルは今回独立再検証していない。全会話の完全保存を保証しない（manifestの範囲外、別チャット、初期履歴、添付資料は未確認）。本書は索引であり原文の代替ではない。
docs/audit/phase-5-00c-original-integrity-final.md: 154原文の累積Blob照合とローカルSHA256一致の報告。単一コミット固定全件再取得ではない。registry/remote-blob-sample.json、remote-blob-verification-001〜012.jsonが証跡。

## 正式PHASEとゲート
IM-10 (0610-assistant, 0611-user) を正本とする。PHASE1 正式仕様・統合原則、2 データ構造、3 18数理モデル、4 統合実装設計は承認済み。5 仕様登録・実装・単体・統合試験、6 長期検証・係数調整、7 正式公開。現在5-00C。各ゲートは承認記録と実測証拠で判定し、以下は運用上の要約で新規承認条件ではない。
5内のIM-10ロードマップ: 00 SPECIFICATION（仕様固定・登録）、01 FOUNDATION（ID/時間/RNG/台帳/取引/保存）、02 GENESIS（地理/人口/六文明）、03 SURVIVAL（人口/食糧/水/移住/疾病）、04 ECONOMIA（都市/産業/物流/市場/貨幣/金融/財政）、05 SOCIETAS（国家/階級/思想/政党/議会/宗教/王朝/権威）、06 IMPERIUM（外交/戦争/統合/帝国/分裂/亡命/辺境）、07 CULTURA（科学/技術/文化/芸術/観光/環境）、08 HISTORIA（永久歴史/因果/LEGACY/百科事典/歴史地図）、09 INTEGRATION（18モデル双方向フィードバック/UI）、10 VALIDATION（長期・係数・端末）、11 RELEASE（検証済み公開）。10/11は全体PHASE6/7に対応する工程名。実装順は歴史発展順ではない。保存と基本UIは初期から。
完成: 仕様適合、実装、単体、統合、長期検証を全て満たす。仕様ごとの六段階（承認/詳細設計/実装/単体合格/統合合格/長期合格）。八試験種（単体、保存則、統合、再現性、回帰、障害、創発性、性能操作）。必須試験実測、端末・公開URL確認、互換性・ロールバック・既知問題記録。正式公開はmainの安定版、タグ、変更履歴。未実行試験を合格扱いしない。具体的閾値は原文から取得する。

## 現在の監査台帳（docs/audit/registry/）
- fields-ds01-07.json (452), fields-ds08-14.json (892): 1344抽出行、全名称該当行一致。field-source-and-catalog-audit.json、field-table-classification.json: 936属性、408管理主体カタログ。カタログは削除しない。
- field-name-review-queue.json: 同名120群340出現。field-semantic-review-001〜003.json: 一次審査済み、意味的統合未確定。異名同義は未完了。
- sm-source-index-01-06.json, sm-source-index-07-18.json, sm-responsibility-sections.json (13明示節), integration-source-evidence.json: DS/SM/IM計42原文の取得記録。
- im03-owner-domains.json: 17領域責任、SM01共通数理。ds-sm-routing-draft.json: 252セル、27候補接続、936属性（410単一候補、453複数、73エンジン）、IM02の18更新間隔。候補外は依存なしを意味しない。
- attribute-owner-review-001/002.json: 483+453=936行の原文証跡。single-domain-semantic-triage.json 390、remaining-attribute-semantic-triage.json 546: 全936のルールベース一次分類。正式書き込み責任0/936。DS01共通20、DS14エンジン73はSMに一律割当しない。
- owner-boundary-review-001.json: 12優先属性、35構造390属性のグループ化。owner-evidence-finance-population-001.json: 7属性の領域責任根拠（SM03人口3、SM06金融4）、具体的writeOwner未確定。financial-population-update-evidence.json: 原文抜粋。owner-boundary-evidence-002.json: 4原文の境界キーワード証跡、今回再取得済み。
- effective-overrides.json: C-008 soil.recovery SM16 0.01/year（SM04 0.02を置換）、C-001 checkpoint.interval 250 simulation_year adaptive。いずれもPROVISIONAL。parameters-sm02-10.json、parameters-sm11-18.jsonは候補。承認根拠の再確認と単位・適用条件・競合整理が必要。

## 未解決と依存関係
OWNER-001: SM04 0562行859は実体経済が食糧在庫・加工・消費、IM03 0596行76はSM04が食糧生産・在庫。在庫種類・取引・輸送中在庫の責任分離を全文で確認し、解消不能な重大矛盾ならユーザー判断。土壌肥沃度SM04/16、資源残存量SM02/05/16（SM16 0586行641に明示）、思想支持人口DS06行613とSM03/08、宗教所属人口SM03/09、人口死亡と医療・戦争・飢餓、雇用/労働供給、財政政策/金融台帳、宗教権威/人物、国家分裂/統合の境界。現時点で確定したユーザー判断待ちはなし。旧index.htmlのボタン無反応（復元のみ機能）という過去報告は現行再現未確認。
人口保存則 SM03 0560行39–53: 世界人口変化=出生−死亡、移動中含む。DS05 0536行89–93: 分割統合・少数民族・重要人物個別化で人口保存。SM06 0566行219–221: 元本返済と貸倒を分離、貸倒のみで預金消滅しない。DS09 0544行163–198: 複式簿記。IM03: 他モデル直接書込み禁止、変更要求、派生分離。IM04の取引・資源保存則と接続する。テストは未実行。
依存: 原文・承認の正本確認→意味重複/責任/係数/依存/更新周期/保存則→仕様追跡・実装ゲート→共通基盤→個別モデル→統合→長期→公開。承認コピー42・補助資料・manifest外の欠落評価、異名同義、個別writeOwner、係数分類、実装試験は未完了。監査完了を宣言しない。

## GitHub運用
確認できたブランチdevelop/main。IM10ではfeatureも予定。今回mainは変更しない。既存実ファイル構成の全列挙は未実施。予定構成: docs, src/core, src/models, src/data, src/history, src/storage, src/ui, src/workers, config, assets, tests, benchmarks, .github/workflows, index.html, README.md, CHANGELOG.md, IMPLEMENTATION_STATUS.md。存在を仮定せずWorkで列挙。既存監査体系を継承し、原文・承認コピーを上書きしない。各作業で基準SHA、根拠path/line/blob、判定、実行結果、未解決、次工程を記録。可逆的変更を小コミット、再取得検証。mainへの公開は別途承認とゲート。
## 再開第一工程
Workで明示再開後、HEADと本書・指示書・checkpointを取得し差分確認。owner-boundary-evidence-002.jsonを起点に0562/0564/0596/0586の責任節全文とIM04 0598を比較、食糧在庫/土壌/資源の正本・書込・変更要求・派生・輸送を分離しOWNER-001の判定を記録。解決不能なら判断を求め、独立作業は安全範囲で進める。その後936属性の意味審査、異名同義、承認コピー・補助資料、係数、ゲートを順次処理。今回の移行準備中は実施しない。
