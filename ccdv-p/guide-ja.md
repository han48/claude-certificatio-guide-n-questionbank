# Claude Certified Developer - Professional (CCDV-P): 完全学習ガイド

AnthropicのProfessionalレベルの開発者試験に向けた完全な準備ガイドです。Part Iでは試験ドメインごとに1章ずつ、トピック別に内容を解説します。Part IIでは復習しやすいよう公式スキル別に再整理します。Part IIIでは引っ掛け回答、解説付き問題、最終チェックリストを扱います。

2026年11月、公式試験ガイド（バージョン1.0、2026年11月）、Anthropicのプログラムページ、最新のClaude APIおよびClaude Codeドキュメントとの照合により事実確認済みです。

---

## 目次

- [はじめに](#はじめに)
- [試験形式](#試験形式)
- **パート I：本編**
  - [第1章: 高度なエージェントアーキテクチャとオーケストレーション](#第1章-高度なエージェントアーキテクチャとオーケストレーション)
  - [第2章: 本番環境への統合、信頼性、グラウンディング](#第2章-本番環境への統合信頼性グラウンディング)
  - [第3章: オブザーバビリティと本番監視](#第3章-オブザーバビリティと本番監視)
  - [第4章: 高度なデバッグとインシデント対応](#第4章-高度なデバッグとインシデント対応)
  - [第5章: 評価エンジニアリングと品質保証](#第5章-評価エンジニアリングと品質保証)
  - [第6章: 大規模環境でのコストとレイテンシ](#第6章-大規模環境でのコストとレイテンシ)
  - [第7章: ランタイムガードレールと本番セキュリティ](#第7章-ランタイムガードレールと本番セキュリティ)
  - [第8章: ソフトウェア提供のためのエージェントフリート運用](#第8章-ソフトウェア提供のためのエージェントフリート運用)
- **パート II：試験ドメインの要点**
  - [全8ドメイン](#パート-ii試験ドメインの要点)
- **パート III：試験準備**
  - [準備のステップ](#準備のステップ)
  - [引っ掛け回答10選](#引っ掛け回答10選)
  - [試験当日の戦略](#試験当日の戦略)
  - [解説付き問題](#解説付き問題)
  - [6週間学習プラン](#6週間学習プラン)
  - [試験前チェックリスト](#試験前チェックリスト)
  - [リソース](#リソース)

---

## はじめに

CCDV-P（Claude Certified Developer - Professional）は、2026年11月17日に開始された最新のClaude認定資格です。本番環境でClaudeシステムを**運用**するエンジニア、つまり負荷下でも信頼性を維持し、計装と監視を行い、数千のトレースにまたがってのみ現れる障害を診断し、評価によってリリースをゲートし、フリート全体のコストとレイテンシを管理し、敵対的入力に対してツール利用エージェントを堅牢化し、監督の下でソフトウェアエンジニアリング作業を行うコーディングエージェントのフリートを運用するエンジニアを認定します。

試験では[CCDV-F](../ccdv-f/guide.md)で扱う内容（Messages API、tools、Agent SDK、Claude Code）を前提とし、ローンチ後に何が起こるかを問います。ほとんどの問題は、稼働中のシステムから得られる証拠（エラー構成、使用量、トレース、judgeの一致率、レッドチームの発見事項）を提示し、それを説明する要因と修正方法を問います。不正解の選択肢は通常、多少役立つものや後から役立つものです。正解は、証拠が示す原因に直接対処します。

**対象者:** シニアおよびスタッフエンジニア、LLMシステムへ実務を広げるプラットフォーム／サイトリライアビリティエンジニア、稼働中のClaudeアプリケーションに責任を持つソリューションエンジニア。Anthropicのガイドでは、Claude APIとSDK（Messages API、Agent SDK、Claude Managed Agents）、Claude CodeとMCPを日常的に使用し、ファーストパーティAPIデプロイメントとクラウドプラットフォーム上のデプロイメントの違いを理解し、ツール利用エージェントを少なくとも1つ本番環境へデプロイしていることを想定しています。CCDV-Fは推奨される準備コースですが、必須ではありません。

**[CCAR-P](../ccar-p/guide.md)との違い:** アーキテクト試験ではどの設計を選びステークホルダーに何を約束するかを問います。開発者試験では稼働後にそれをどのように運用、測定、修正するかを問います。

## 試験形式

| | |
|---|---|
| 問題数 | 70問：採点対象60問と、区別できない採点対象外の試験用問題10問 |
| 所要時間 | 解答120分、座席滞在時間約135分 |
| 問題形式 | シナリオ型の単一選択および複数選択。各問題に選択数が明記され、部分点はありません |
| 合格点 | 100〜1000の換算スコアで720。レポートにはドメイン別正答率が表示されます |
| 提供方法 | Pearson VUE（オンライン監督試験 OnVUE またはテストセンター） |
| 費用 | 1回につき$175 |
| 登録 | Claude Partner Network組織に所属する人がAnthropic Partner Academyから登録（会社メールでサインイン）。支払いはPearsonのチェックアウトで行います |
| 言語 | 英語または日本語。スケジュール設定時に選択 |
| 前提条件 | なし。CCDV-Fを推奨 |
| 日程変更 | OnVUEは開始1時間前まで、テストセンターは48時間前まで無料 |
| 再受験 | 回ごとに全額。1回目、2回目、3回目の不合格後にそれぞれ14日、30日、90日の待機期間。12か月以内は最大4回 |
| 有効期間 | 12か月。期限前の無料・監督なし更新、期限経過後は監督付きの完全試験 |
| パートナーティア | Claude Partner Networkのティア資格算定にカウント |

### 試験ドメイン

公式ガイドに記載された番号です：

| ドメイン | 配点比率 | 採点問数（目安） | 主な内容 |
|----------|----------|-------------------|----------|
| 1. Advanced Agent Architecture and Orchestration | 17% | 約10問 | マルチエージェントパターン、durable execution、大規模アーキテクチャ、contextとmemory |
| 2. Production Integration, Reliability, and Knowledge Grounding | 20% | 約12問 | 障害クラス別処理、スループットとクォータ、MCPと変更管理、大規模検索 |
| 3. Observability and Production Monitoring | 12% | 約7問 | テレメトリ、SLIとSLO、ドリフト検出、大規模トレース分析 |
| 4. Advanced Debugging and Incident Response | 10% | 約6問 | 複雑な障害診断、インシデント対応、学習ループ |
| 5. Evaluation Engineering and Quality Assurance | 12% | 約7問 | オフライン評価システムとゲート、judgeエンジニアリング、オンライン品質 |
| 6. Cost and Latency Optimization at Scale | 8% | 約5問 | フリートのコストアーキテクチャ、ルーティング、キャッシュ診断、レイテンシエンジニアリング |
| 7. Runtime Guardrails and Production Security | 11% | 約7問 | 多層ガードレール、脅威防御とレッドチーミング、アイデンティティと監査 |
| 8. Agent Fleet Operations for Software Delivery | 10% | 約6問 | 並列コーディングエージェント、AIコードレビュー、無人実行、組織全体の設定 |

---

# パート I：本編

## 第1章: 高度なエージェントアーキテクチャとオーケストレーション

### 1.1 本番環境におけるマルチエージェントオーケストレーション

| パターン | 動作方法 | 注意点 |
|---------|-------------|------|
| Supervisor / worker | orchestratorが計画し、サブタスクを割り当て、結果を統合する | supervisorのcontextがworkerの生出力で埋まる。コンパクトな要約を返す |
| Parallel dispatch | 独立したサブタスクを、分離されたcontextで同時実行する | 「独立」に見えるタスク間の隠れた依存関係。マージルールのない競合結果 |
| Context isolationによる委任 | subagentにはタスクに必要な情報だけを与え、結果を返す | contextの共有過多（コスト、漏えい）または共有不足（subagentが推測する） |
| Approval flow | 影響の大きい操作の前に、人の承認でステップを停止する | 全ステップで承認（レビュー担当者の疲労）または不可逆操作で承認なし |

テスト対象となるのはエージェント間の障害です。黙って失敗するworkerと、空の結果を「何も見つからなかった」と解釈するsupervisor、同じリソースを編集する2つのworker、1つのworkerがタイムアウトしたためにfan-out全体を再試行するorchestratorです。各ハンドオフには明示的な契約を設計します。入力、戻り値、障害の報告方法を定義します。

### 1.2 Durable executionとstate

長時間稼働するエージェントは、タスク途中の中断、再起動、**modelバージョン変更**に耐える必要があります。

- **Session persistence:** 会話とエージェントのstateを、個々のプロセスより長く維持される永続ストレージに保存します。
- **Checkpointing:** 完了したステップごとに実施内容と次のステップを記録し、再起動時に最初からやり直さず再開できるようにします。
- **Idempotentステップによる再開:** 再開したステップが既に実行済みなら、副作用を二重に実行しません。
- **Memory architecture:** 永続的な事実と決定を、エージェントが開始時に読み取るmemory storeへ保存します。transcriptはmemoryシステムではありません。
- **バージョン変更:** checkpointは次のmodelバージョンにも意味を持つ必要があります。現在のmodelが生成元のmodelや会話に紐付けるthinking blocksなど、不透明でmodel依存のartifactは引き継げませんが、記録したstateと要約は引き継げます。

### 1.3 大規模環境でのアーキテクチャ選択

稼働中のシステムは、再設計のための証拠そのものを生み出します。実入力の多様性を固定経路では処理できないことが品質データで示されたら、**workflowからagentへ移行**します。常に同じ数本の経路を辿る一方で、agentの価格とばらつきを負うとコストと信頼性データが示せば、**agentからworkflowへ移行**します。チームレベルでは、**agent harness**（カスタムループ、Agent SDK、Managed Agents）、フレームワーク、再利用可能なパターンを標準化し、チームごとにtracing、retry、承認を別々に実装しないようにします。

### 1.4 Contextとmemoryアーキテクチャ

context制限またはコスト上限に近づくエージェントでは次の手法を使います。

| 手法 | 役割 | 適用場面 |
|------|------|----------|
| Context editing | 閾値を超えた古いtool結果（または古いthinking blocks）を削除する | 古い結果が不要になったtool重視のループ |
| Compaction | 以前の履歴を短い形式に要約する | 決定の流れを維持する必要がある長い会話 |
| Persistent memory | agentがwindow外の永続メモに書き込み、読み取る | 1セッションを超えて保持する知識 |
| Mid-conversation system messages | キャッシュ済みsystem promptを編集せず、会話へ運用指示を追加する（対応model向け） | キャッシュを無効化せずにセッション中の指示を変更する |
| Tool searchによるdeferred loading | 適切なtoolが検索で見つかるまで、大規模なtoolカタログをcontext外に保持する | 数十〜数百のtool |
| Programmatic tool calling | Claudeがcode executionからtoolを呼び、中間結果をcontextに流さない | 中間出力をmodelが読む必要のない多数の呼び出し |

context問題をcontext window拡大で解決してはいけません。それは限界を先送りするだけで、何がwindowを埋めるかは管理できません。

## 第2章: 本番環境への統合、信頼性、グラウンディング

### 2.1 信頼性エンジニアリング: 障害クラスで分岐する

本番クライアントは障害クラスを区別する必要があります。クラスごとに異なる処理が必要だからです。

| シグナル | クラス | 処理 |
|--------|-------|------|
| 429 `rate_limit_error` | キャパシティ | `retry-after`に従ってバックオフし、キューイングし、低優先度負荷を削減する |
| 500 `api_error`, 529 `overloaded_error` | 一時的なサービスエラー | ジッター付きの指数バックオフを上限付きで実行し、継続障害時はサーキットブレークする |
| 400 `invalid_request_error` | アプリ側の不具合 | リクエストを修正し、変更せずに再試行しない |
| `stop_reason: "refusal"`（HTTP 200） | 安全性による拒否 | 再表現、ルーティング、文書化されたフォールバックmodelなどの安全処理経路を使う。無条件retryはしない |
| `stop_reason: "max_tokens"` | 出力予算 | 予算を増やすか継続する。retryでは切り詰めが再現される |
| `stop_reason: "model_context_window_exceeded"` または400「prompt is too long」 | context | 入力をトリミング、圧縮、分割する |

これらすべてに一律のretry経路を使うことは典型的な根本原因です。拒否や切り詰めではコストを増やすだけで解決しません。

クライアント周辺の制御は次のとおりです。

- **Circuit breaker**はクーリング期間中、障害中の依存先への呼び出しを停止し、劣化したmodelやリージョンがタイムアウトを蓄積させないようにします。
- **Graceful degradation**はmodelが利用できなくても製品を役立たせます。キャッシュ回答、簡易経路、「しばらくしてから再試行してください」などです。
- **フォールバック**はmodel、リージョン、プラットフォーム間でトラフィックを継続しますが、**機能パリティ**を尊重します。フォールバック先のプラットフォームやmodelは、主要リクエストが使用する機能（tool type、beta、parameterなど）をサポートしない場合があります。フォールバック経路も同じリクエストでテストします。

公式SDKは接続エラー、429、5xxに対し指数バックオフで自動retryします（既定は2回、設定可能）。その上のポリシーはアプリ側で決定します。すべてのレスポンスの`request-id`ヘッダーを記録します。Anthropicサポートがリクエストを特定するためです。

### 2.2 スケールとスループット

レート制限は**requests per minute**、**input tokens per minute**、**output tokens per minute**で測定されます。ほとんどのmodelでは、input-token制限にキャッシュされていない入力だけをカウントします。キャッシュ読み取りはカウントせず、キャッシュ書き込みはカウントします。したがってキャッシュはコスト削減だけでなく実効スループットも向上させます。対処前に**制約となっている要因**を特定します。

| 証拠 | 制約 | レバー |
|------|------|------|
| トークン量が少ないのに429 | リクエストレート | リクエストをバッチ化し、呼び出し回数を減らして大きくする |
| 長い反復prefixがあり、input-token制限で429 | input tokens | キャッシュ、contextのトリミング |
| 従来の待機不要な大量処理がライブトラフィックと競合 | 誤ったレーン | Message Batches APIへ移す（50%割引、非同期） |
| 1テナントのスパイクですべてのクォータが消費される | 分離不足 | テナント別クォータ、キュー、workspace |

本番パターンには、**バックプレッシャー付きキューイング**（ランダムに失敗させず、処理可能な速度で作業を受け付け、上流へ「速度を落とせ」と伝える）、環境または製品ごとの**workspace分離**（制限と支出上限を個別に適用）、タスクあたりの実測トークン数×予測量による**キャパシティプランニング**があります。

### 2.3 本番MCPと変更管理

- **リモートMCPサーバー**には実際の認証（OAuthまたはスコープ付きトークン）、toolとスキーマのバージョニング（フィールド名変更は全クライアントに対する破壊的変更）、本番サービスと同等の監視が必要です。
- **Gatewayとルーティング**は、modelおよびMCPトラフィックの認証、ログ、クォータ、ポリシーを一元化し、プラットフォーム間で**設定パリティ**を維持します（リクエスト先が変わっても同じmodel設定、tool、制限）。
- **modelバージョン移行**は、切り替え前に回帰テストスイートで破壊的な挙動変更を検証します。
- **Prompt更新**はコードと同様にバージョニングし、少量のトラフィックから段階的にロールアウトし、品質とコストを監視し、迅速な**ロールバック**経路を用意します。

### 2.4 大規模環境での検索とグラウンディング

| 選択肢 | 適用場面 |
|--------|---------------|
| tool付きAgentic search | 探索的・マルチホップの質問、頻繁に変わるコーパス、レイテンシより正確性 |
| RAGパイプライン（chunk、embed、index、retrieve） | 大規模コーパス、ルックアップ型の質問、厳しいレイテンシ |
| ハイブリッドキーワード＋意味検索、その後re-ranking | 自然言語と混在する正確な識別子、多数の近似一致 |

グラウンディングの実践として、**ソースを引用**（APIのcitations機能または検索結果のcontent blocksが各主張の根拠を返す）、**不確実性を明示**（「ドキュメントに記載がない」は許容される回答）、model自身の自己評価ではなく、**下流へのconfidence signal**（retrievalスコア、citationカバー範囲）を公開します。

検索品質の障害は**段階ごとに診断**します。クエリは適切に構築されたか、retrievalは正しい候補を返したか、re-rankingは候補を保持したか、generationは候補を使用したか。正しいパスが取得されているのに回答が不正ならgenerationまたはグラウンディングの障害です。取得されていなければretrievalの障害です。

## 第3章: オブザーバビリティと本番監視

### 3.1 テレメトリと計装

デバッグ性とプライバシーを同時に確保します。

- **エージェントループの分散トレース:** タスクごとに1トレース、model callとtool callごとに1span、subagent間を親子リンクで結びます。Claude SDKはプロセス内でOpenTelemetry spanを出力でき、APIはサーバー側spanをバックエンドへ配信できます（執筆時点では両方ともbeta）。content modeでpromptとresponseをexportするか決定します。
- **トークンとコストのメトリクス:** すべてのレスポンスの`usage`（`input_tokens`、`output_tokens`、`cache_creation_input_tokens`、`cache_read_input_tokens`）から取得し、model、tenant、featureでタグ付けします。タスク別・tenant別コストを管理可能な合計として把握できます。
- **キャッシュ診断:** キャッシュヒット率（total inputに対するcache reads）。デプロイ後の急落は通常、キャッシュされたprefixが変わったことを意味します。
- **グラウンディングと推論のトレーサビリティ:** 各回答がどのパスやtool結果を根拠にしたか。
- **構造化ログイベント:** free textではなく、stop reason、error type、request ID、latency、retry回数を記録します。
- **プライバシー制約下のコンテンツキャプチャ:** デフォルトはメタデータのみ、コンテンツはマスキングまたはサンプリング、閲覧者を制限し、自社ログでもプロバイダーでもzero-data-retentionの約束を守ります。

組織レベルのレポートでは、Usage and Cost APIが使用量と支出を返します。Claude CodeはOpenTelemetryメトリクスとイベントをexportでき、組織はmanaged settingsで強制できます。

### 3.2 SLI、SLO、アラート

LLMサービスには稼働時間以外の指標が必要です。

| SLI | 理由 |
|-----|------|
| クラス別availabilityとerror rate | 429、5xx、400は意味が異なる |
| レイテンシ: time to first tokenと合計 | ユーザーは前者、パイプラインは後者を感じる |
| Refusal rateとtruncation rate | 急増はprompt、model、予算の変更を示す |
| サンプルオンライン評価のquality score | 確信を持った誤答を検出できる唯一のシグナル |
| タスク別・tenant別コスト | 暴走ループや不正利用はここで最初に現れる |

これらにSLOを設定し、単発の変動ではなくburn rateでアラートし、**model更新後のドリフト**を特に監視します。挙動の劣化はエラーではなく、length、refusal rate、tool-call count、quality scoreの変化として現れることがよくあります。異常な使用量（tenantのトークン使用量が10倍になる）はコストとセキュリティの両方のシグナルです。

### 3.3 大規模環境でのトレース分析

毎分数千のトレースでは、個別にすべてを読むことはできません。

- **サンプリング:** tail-basedで全エラー、全低速または高コストトレースを保持し、残りはランダムサンプルします。
- **集約:** model version、prompt version、tool、tenant、input typeでグループ化します。
- **Failure-cohort分析:** 障害トレースの共通点（ドキュメント形式、tool、時間帯、tenant）を見つけ、それが障害の何割を説明するかを定量化します。システム的問題は個別トレースでは見えず、コホートでは明確になります。

## 第4章: 高度なデバッグとインシデント対応

### 4.1 複雑な障害の診断

障害が発生する場所を切り分けます。**model output**、**agent harness**（ループ、hooks、state handling）、**tool**、**data**（検索コンテンツ、入力）です。

- **マルチターン障害:** トレースが正常実行と分岐する最初のターンを特定します。可視的な障害は数ターン後に現れることが多いです。
- **マルチエージェント障害:** 各ハンドオフを確認します。workerが失敗したのか、supervisorが結果を誤読したのか。
- **非決定的障害:** 結論を出す前に同じ入力で複数回再現します。20分の1の障害を確認するには20回以上の実行が必要です。
- **Refusal:** 独立した障害クラスです（`stop_reason: "refusal"`、カテゴリは`stop_details`）。他の変更をする前に、入力のどの要素がトリガーかを確認します。
- **Retrieval-grounding障害:** 第2章4節の段階的診断を参照します。
- **サーバーtoolループのpause**（`stop_reason: "pause_turn"`）はエラーではありません。レスポンスをそのまま返せばターンは継続します。

### 4.2 インシデント対応と学習ループ

停止または品質劣化時は次の手順を実行します。

1. **トリアージ:** 対象範囲（model、tenant、feature）、重大度、その直前の変更を特定します。
2. **緩和:** promptまたはmodelバージョンをロールバックし、フォールバックへ切り替え、featureを無効化、負荷を削減します。根本原因を特定する前にサービスを復旧します。
3. **連絡:** ユーザーとステークホルダーへ、正確な対象範囲とともに状況を伝えます。
4. **学習:** 非難しないポストモーテムを作成し、具体的な成果として**障害の回帰eval case**、より早く検知できる**監視カバレッジ**、リリースプロセスの修正を残します。

インシデントがeval caseとmonitorにならなければ、気づかれず再発します。

## 第5章: 評価エンジニアリングと品質保証

### 5.1 オフライン評価システム

- 実トラフィックから作る、既知の割合で稀な難ケースを含む**golden set**。
- prompt、model、tool、agentの変更ごとに実行する**回帰テストスイート**。
- **行動チェック:** スキーマの妥当性、正しいtoolの呼び出し、citationの存在、想定された場所での拒否。
- **検索メトリクス:** retrieval precision、recall、回答の**groundedness**。
- 明示的な**リリース基準**を持つ**CI/CDゲート:** 平均値に関係なく、どのスライスも閾値以上の劣化を許さない。
- **スイートの長期的妥当性:** **contamination**（テストケースがpromptや例に漏れる）、**saturation**（すべてが100%となり識別力を失う）、**coverage gaps**（新機能や入力タイプのテストケース不足）。製品の変化に合わせてスイートを更新・拡張します。

### 5.2 LLM-as-judgeエンジニアリング

judgeは測定機器です。信頼する前に校正します。

- サンプルセットでの**人手ラベルとの一致**。偶然一致を補正するCohen's kappaなどのinter-rater reliability統計で測定します。
- **Rubric設計:** 明確な基準、明示的なスケール、スコアごとに根拠となる文を要求し、採点前に推論させます。
- **バイアスとposition effect:** ペア比較では順序をランダム化または交換し、一貫した判定だけを採用します。冗長性を制御し、採点対象とは異なるmodelのjudgeを優先します。
- **バージョン間のjudgeドリフト:** judge modelが変わったら再校正します。
- **ゲート権限**は一致が許容範囲になるまで与えません。未校正judgeによるゲートは、誤った理由で全てを通すか全てを止めます。

### 5.3 オンライン品質測定

オフラインスイートでは実ユーザーの利用を捉えきれません。実環境で測定します。採点用に**本番トラフィックをサンプリング**し、事前定義したメトリクスとサンプルサイズで**A/Bテスト**を行い、**フィードバックループ**（good/bad評価、修正、エスカレーション）をevalセットへ接続します。タスクに合うメトリクスを選びます。抽出はフィールド精度、生成はrubricスコア、エージェントはタスク成功とステップ数、検索根拠回答はgroundednessです。

## 第6章: 大規模環境でのコストとレイテンシ

### 6.1 コストアーキテクチャ

- タスクあたりトークン×処理量から**modelコストを予測**し、ルート別・tenant別に分割します。
- **Routingとcascade:** 安価なmodelが処理できるものは処理させ、残りをエスカレーションします。測定に基づきタスク種別でルーティングします。cascade構築前に簡易オプションを測定します。低effortの高性能modelが、high effortの旧modelと同等になる場合があります。
- **キャッシュ戦略:** 安定コンテンツを優先し、変更頻度でbreakpointを設定します（リクエストあたり最大4個）。`cache_read_input_tokens`とヒット率で診断します。キャッシュ書き込みはinput価格の1.25倍（5分）または2倍（1時間）、読み取りはinput価格の10分の1以下です。キャッシュはmodelごとにスコープされるため、model間cascadeは再利用できません。
- **バッチとリアルタイム:** 従来待機不要な処理はMessage Batches APIで価格が半額になります。
- **Tenant別予算:** gatewayでtenantまたはworkspaceごとの支出上限を強制し、自律実行にはトークンまたはドル予算を設定します。

### 6.2 レイテンシエンジニアリング

ユーザーがチャットで感じる**time to first token**（TTFT）と、パイプラインが完全な結果を待つ**total latency**を区別します。

| レバー | 改善対象 |
|-------|---------|
| Streaming | ユーザーの体感レイテンシ（TTFT）。合計時間は変わらない |
| 長い安定prefixのcache checkpoint | TTFTとコスト |
| 並列tool実行 | toolが多いターンの合計時間 |
| 深い推論を不要とするルートでeffortを下げる | 合計時間とコスト |
| 高速tier、または提供される高速mode | 品質または価格とのトレードオフで出力速度を改善 |

選択前にレイテンシプロファイルを測定します。長いpromptでTTFTが遅ければキャッシュ、逐次tool callが多くて合計が遅ければ並列化です。

## 第7章: ランタイムガードレールと本番セキュリティ

### 7.1 ランタイムガードレールシステム

エージェントのリスクプロファイルに応じて制御を多層化します。

- **入力・出力フィルタリング**、modelやログへコンテンツが渡る前の**PIIマスキング**
- **Hookベースのポリシー強制**（Claude CodeとAgent SDKのhooks）とコードで強制する**破壊的操作防止**
- 本番システムや認証情報を公開しないtool・Webアクセスをエージェントに与える**サンドボックス**
- 不可逆操作の**承認ゲート**と**決定論的強制**。modelが会話でゲートを突破できない
- **拒否処理と安全フォールバック:** refusalをretryループではなく定義済み経路へルーティング
- **False positive / false negativeチューニング:** 正当な作業を遮断するフィルターは迂回されます。実トラフィックで両エラーを測定して調整します

Claude Codeではpermission ruleが**deny、ask、allow**の順で評価されます。allow ruleはdenyの例外を作れません。Managed settingsはprojectとuser settingsより上位で、組織はeffortや許可MCPサーバーなどを一元的に制限できます。

### 7.2 脅威防御と敵対的テスト

ツール利用エージェントで最もリスクが高い組み合わせは、**private dataへのアクセス＋untrusted input＋external communication channel**です。3つすべてが揃うと、注入された指示でエージェントがexfiltration経路になり得ます。主な脅威は次のとおりです。

- チケット、メール、Webページ、ドキュメント、tool結果経由の**prompt injection**
- tool説明の改ざんや植え付けられたmemoryが後続の挙動を操作する**tool／memory poisoning**
- メール、Webリクエスト、URLに埋め込むデータ、共有場所へのファイル書き込みによる**データ流出経路**
- ゲートなしで機械的な速度で影響を及ぼす操作を実行する**unsafe autonomy**

多層防御は、タスク範囲へのデータアクセス制限（チケット自身のアカウント）、宛先・ドメインのallowlistまたは外部送信の承認、tool結果内のuntrustedコンテンツをデータとして扱うこと、MCPサーバーの検証とpinningなど、**決定論的**制御で組み合わせを断ちます。system promptの警告は強制可能な境界ではありません。**レッドチーム**演習は高リスク経路を狙い、回帰テストにします。ガイドが挙げるフレームワークは、**OWASP Top 10 for LLM Applications**と、**Generative AI Profile**を含む**NIST AI Risk Management Framework**です。

### 7.3 アイデンティティ、秘密情報、監査

- **Agent identity:** 各agentまたはサービスに、代行するユーザーとは別の固有アイデンティティと権限を付与し、行為を帰属可能にします。
- **Workload identity federation:** 長期的なstatic API keyを置き換えます。workloadはプラットフォームidentityを短期認証情報と交換し、漏洩やローテーション対象のkeyをなくします。
- **秘密情報管理:** 残存する秘密はsecret managerに保存し、prompt、code、imageには含めません。
- agentとタスクごとの**最小権限tool権限**。
- 副作用を伴うtool call、承認、権限変更、代理実行者などのセキュリティ関連操作を**監査ログ**します。

## 第8章: ソフトウェア提供のためのエージェントフリート運用

### 8.1 並列コーディングエージェント

大規模なエンジニアリングタスクでは、モジュール、サービス、失敗テストごとに独立した単位へ分解し、**分離されたgit worktreeで並列agentを実行**してファイルの競合を防ぎ、**マージと競合解決戦略**を事前に計画します（小さく分離可能な変更、マージ順序、競合を解決するintegration agentまたは担当者）。フリートテレメトリは、同じ不安定テストで多数のagentが失敗、重複タスクの二重作業、一部の暴走セッションへのコスト集中など、フリートレベルの障害を可視化します。

### 8.2 検証とAIコードレビュー

生成が人によるレビューを上回ると、検証がボトルネックになります。

1. AIコードレビューを**shadow mode**で導入します。コメントは出しますが、処理はブロックしません。
2. 同じpull requestで人によるレビューと比較して**校正**します。何を検出し、何を見落とし、どの程度誤るかを把握します。
3. 信頼性が確認されたカテゴリだけ、**マージをゲート**させます。
4. 必要な箇所には**人の監督**を残します。変更の承認責任は人が持ち、AIレビューは基準を上げるもので責任を置換しません。

### 8.3 無人実行とイベント駆動実行

エージェントは目標達成、スケジュール、イベント（例: **CI/CDインシデント一次対応**。失敗したpipelineをトリアージし修正案を提示）に応じて実行します。無人実行には次が必要です。

- **明示的な権限:** 誰も回答できないpermission promptで待ち、CIタイムアウトまで停止する場合があります。permission mode（例:事前承認外をすべて拒否する`dontAsk`）と許可toolを明示します。
- **予算:** 実行ごとの支出またはトークン上限（`claude -p`は最大予算を指定可能）。ループが一晩で高額請求を生まないようにします。
- 完了または失敗時の**通知**、権限外の要求を人へ**エスカレーション**する仕組み、長時間実行の再開可能な**checkpointing**。
- **クリーンな設定:** スクリプト実行ではpipelineが意図する設定だけを読み込みます（`claude -p --bare`はローカル検出されたhooks、plugins、MCP servers、CLAUDE.mdをスキップ）。

### 8.4 組織全体のコーディングエージェント設定

- ユーザーが上書きできない、中央配布の**managed settingsとpolicies**。拒否コマンド、permission defaults、effort上限、サンドボックス要件、テレメトリ。
- **MCP allowlist:** 承認サーバーだけを接続可能。
- 開発者全員へ**テレメトリ**を強制し、組織が使用量、コスト、エラーを把握。
- 認証、ログ、クォータを一元化するmodelトラフィックの**gatewayルーティング**。
- **共有ガバナンス:** prompt、Skill、MCPサーバーをチーム間で共有する前に、品質と安全性の基準（レビュー、テスト、owner、バージョン）を満たし、通常は社内マーケットプレイスからバージョン付きpluginとして配布します。

---

# パート II：試験ドメインの要点

## ドメイン1: Advanced Agent Architecture and Orchestration (17%)

**試験スキル:** Multi-Agent Orchestration、Durable Execution and State Management、Architecture Selection at Scale、Context and Memory Architecture。

**知識:** supervisor/worker、parallel dispatch、分離、approval flowと各障害。永続化、checkpointing、冪等再開、memory、model変更への耐性。workflowとagentの進化判断の根拠。contextとmemoryの6つの手法。

**実施できること:** マルチエージェントトレースで失敗したハンドオフを特定する。長時間agentを再起動可能にする。本番データに基づきパターン変更を判断する。制限に近いagentのcontext方針を選ぶ。

**アンチパターン:** 生のworker出力でsupervisorが溢れる。再起動で副作用を再実行する。context問題に大きなwindowを使う。セッション中にキャッシュ済みsystem promptを編集する。

## ドメイン2: Production Integration, Reliability, and Knowledge Grounding (20%)

**試験スキル:** Reliability Engineering for Claude Services、Scale and Throughput Management、Production MCP and Change Management、Retrieval and Knowledge Grounding at Scale。

**知識:** 障害クラス表。circuit breaker、degradation、feature parityを伴うfallback。RPM、ITPM、OTPMとキャッシュの影響。queueing、backpressure、batch、workspace。リモートMCP認証、スキーマバージョニング、gateway、段階的ロールアウト。agentic searchとRAG、ハイブリッド検索とre-ranking、citationsと不確実性、段階別診断。

**実施できること:** 単一のretry経路をクラス別処理へ分割する。制約となるスループット要因を特定する。promptまたはmodel変更を安全にロールアウトする。グラウンディング障害を段階別に特定する。

**アンチパターン:** refusalとtruncationをretryする。実リクエストでテストしないfallback。バージョン管理されないtoolスキーマ。精度問題に検索チャンクを増やす。

## ドメイン3: Observability and Production Monitoring (12%)

**試験スキル:** Telemetry and Instrumentation、Production Monitoring and Alerting、Trace Analysis at Scale。

**知識:** model callとtool callごとのspanを持つtraces。usageフィールドとcache hit rate。request ID付き構造化イベント。プライバシーを考慮したコンテンツ取得。LLM固有のSLI。burn-rateアラート。model更新後のドリフトシグナル。tail-based samplingとfailure cohorts。

**実施できること:** プライバシー制約内でagentループをend-to-end計装する。SLIとSLOを定義する。エラーを出さない挙動の劣化を検出する。トレースcohortからシステム的問題を定量化する。

**アンチパターン:** デフォルトでコンテンツ全量を記録する。稼働時間だけを監視する。システム的問題を個別トレース閲覧で探す。

## ドメイン4: Advanced Debugging and Incident Response (10%)

**試験スキル:** Complex Failure Diagnosis、Incident Response and Learning Loops。

**知識:** 4つの原因（model output、harness、tool、data）。マルチターン、マルチエージェント、非決定的障害の診断。refusalとpause_turn処理。triage、緩和、rollback、連絡。eval caseとmonitorを生み出すポストモーテム。

**実施できること:** トレースから障害原因を切り分ける。稀な障害を再現する。根本原因分析前にサービスを復旧する。インシデントを回帰カバレッジへ変える。

**アンチパターン:** 1回の実行で結論を出す。pause_turnをエラーとして扱う。rollback可能なのに停止中の障害で先行修正を行う。evalやmonitorを伴わないポストモーテム。

## ドメイン5: Evaluation Engineering and Quality Assurance (12%)

**試験スキル:** Evaluation System Design、LLM-as-Judge Engineering、Online Quality Measurement。

**知識:** golden set、回帰スイート、行動チェック、検索メトリクス、CIゲートとリリース基準。contamination、saturation、coverage gap。judge校正、inter-rater reliability、position bias、verbosity bias、judge drift。ライブサンプリング、A/Bテスト、フィードバックループ、タスク種別別メトリクス。

**実施できること:** prompt、model、agent変更のリリースゲートを設計する。スイートを長期間有効に保つ。judgeを校正し、人間と一致するまでゲート権限を保留する。ライブトラフィックで品質を測定する。

**アンチパターン:** 未校正judgeでゲートする。常に合格する飽和スイート。失敗スライスを隠す平均値。

## ドメイン6: Cost and Latency Optimization at Scale (8%)

**試験スキル:** Cost Architecture at Scale、Latency Engineering。

**知識:** コストモデリングと予測。ルーティングとcascade。キャッシュ戦略、価格、診断。バッチの経済性。tenant別予算。TTFTとtotal latency。streaming、並列tool、cache checkpoint、effort。

**実施できること:** 支出集中箇所を特定しレバーを選ぶ。tenant予算を強制する。プロファイルに合うレイテンシレバーを選ぶ。

**アンチパターン:** 低effortの単一modelを測定する前にcascadeを作る。パイプラインの合計レイテンシにstreamingを使う。自律実行に無制限予算を設定する。

## ドメイン7: Runtime Guardrails and Production Security (11%)

**試験スキル:** Runtime Guardrail Systems、Threat Defense and Adversarial Testing for Agentic Systems、Identity, Secrets, and Audit at Scale。

**知識:** ガードレールの階層。deny-ask-allowとmanaged settings。private data、untrusted input、external communicationの高リスク組み合わせ。injection、poisoning、exfiltration、unsafe autonomy。レッドチーミング。OWASP Top 10 for LLM ApplicationsとNIST AI RMF。agent identity、workload identity federation、audit logging。

**実施できること:** 決定論的制御でexfiltration経路を塞ぐ。フィルターのfalse positiveとfalse negativeを調整する。レッドチーム演習を設計する。static keyをfederated identityへ置換する。

**アンチパターン:** prompt警告をセキュリティ境界にする。防止が必要な箇所で検知（logging）のみ行う。shared static key。allow ruleがdenyを回避する。

## ドメイン8: Agent Fleet Operations for Software Delivery (10%)

**試験スキル:** Parallel Agent Orchestration for Engineering Work、Verification and AI Code Review Operations、Unattended and Event-Driven Agent Operations、Organization-Wide Coding Agent Configuration。

**知識:** worktree分離とmerge戦略。フリートテレメトリ。AIレビューのshadow mode、校正、ゲート。無人実行のpermission mode、予算、checkpoint、通知、エスカレーション。managed settings、MCP allowlist、テレメトリ、gateway、共有ガバナンス。

**実施できること:** 大規模変更を安全にfan outする。人の所有権を失わずAIレビューを導入する。CI agentを停止・超過せず無人実行する。組織全体のポリシーを設定する。

**アンチパターン:** 1つのworking treeで並列agentを動かす。校正前にAIレビューでmergeをゲートする。無人実行でpromptを待つ。未レビューのSkillとMCPサーバーを共有する。

---

# パート III：試験準備

## 準備のステップ

順番に2段階で進めます。試験がPearson VUEへ移行した際、Anthropicの模擬試験は廃止されました。公式試験ガイドのサンプル問題3問が残っています。

| Step | リソース | 費用 |
|------|----------|------|
| 1. 用語を学ぶ | 公式試験ガイド、Anthropic Academyの無料Developer - Professional準備コース、前提知識としてのCCDV-Fガイド | 無料 |
| 2. 原典へ | [Claude Developer Platform docs](https://platform.claude.com/docs)（エラー、レート制限、キャッシュ、context管理、オブザーバビリティ、セキュリティ）と[Claude Code docs](https://code.claude.com/docs)（settings、permissions、hooks、plugins、headless） | 無料 |
| 5. 実際に運用する | 公式ガイド推奨に従い、tracing、コストテレメトリ、SLO、ゲート用evalスイート、多層ガードレール、ポストモーテム演習を備えたtool利用agentを1つ実行する | 無料 |

## 引っ掛け回答10選

| 引っ掛け | なぜ不適切か |
|------|-------------|
| Retry-everything | Refusal、truncation、400は個別経路が必要。retryはコストを増やす |
| Bigger-window | context windowを拡張するだけでは限界が先送りされる。windowを埋める内容を管理する |
| Prompt-as-boundary | system prompt警告ではexfiltrationを止められない。決定論的制御が必要 |
| Detect-instead-of-prevent | ログとアラートでは不可逆操作を止められない |
| Uncalibrated-gate | 人間と一致しないjudgeでリリースをゲートできない |
| One-run-conclusion | 非決定的障害には複数回の実行が必要 |
| Fix-forward-in-an-incident | サービスを先に復旧し、根本原因特定前にrollbackする |
| Untested-fallback | リクエストが使う機能をfallbackが持たなければ、必要時に失敗する |
| Unattended-without-limits | permission mode、予算、エスカレーションがなければ停止とコスト暴走を招く |
| Allow-overrides-deny | denyが優先。managed settingsはprojectとuser settingsより上位 |

複数選択では各選択肢を個別に検証します。選択した中に引っ掛けが1つでもあると不正解になります。

## 試験当日の戦略

70問を120分で解くため、1問約1.7分です。10問は区別できない採点対象外問題です。ほとんどの設問は証拠を提示します。選択肢を見る前に、それが示すもの（混合障害クラス、position bias、不足する制御、制約要因）を読み取ります。一般的に役立つ選択肢より、証拠が示す原因に対処する選択肢を優先します。選択数を確認し、3分を超えそうならフラグを付け、明確な誤りを見つけた場合だけ回答を変更します。

## 解説付き問題

試験形式に合わせた新規問題12問です。（本ガイド用に作成）

**Q1.** ドキュメント処理サービスは各リクエストを1つのretry wrapperに通します。成功でないリクエストはバックオフ付きで最大5回retryします。prompt変更後、完了ドキュメント数は増えないのにコストが40%増加しました。ログでは多くのretryが`stop_reason: "max_tokens"`に続いています。何を変更すべきですか？

- A) 長いドキュメントを最終的に通せるよう、retry上限を5から10へ上げる
- B) 重複支出を直ちに止めるため、wrapperからすべてのretryを削除する
- C) 長さ停止用の個別経路を用意する（出力予算を増やすか入力を分割）。429と5xxにはバックオフを維持する
- D) サービスをより小さく安価なmodelへ移し、retryごとのコストを現在より下げる

**解答: C。** 長さ停止はretryで再現するため、各retryは同じtruncationに再度料金を払います。予算または入力の変更が必要です。Aは無駄を増やし、Bは一時的エラーに有効なretryを失い、Dは壊れたループを安くするため品質を犠牲にします。

**Q2.** マルチテナントアシスタントの429レート制限エラーは、ある大口顧客の夜間同期に集中し、その同時刻にほかのテナントの対話リクエストも失敗します。原因を解消する設計はどれですか？

- A) 夜間同期をMessage Batches APIへ移し、テナントごとに固有のクォータとキューを設定する
- B) すべてのクライアントでretry回数を増やし、夜間スパイク中も対話リクエストを生き残らせる
- C) 大口顧客に夜間の静かな時間へ同期を変更するよう依頼する
- D) すべてのテナントを高速modelへ移行し、1分制限に達する前にリクエストを完了させる

**解答: A。** 従来待機不要なバッチ処理はbatchesへ、テナント分離は1テナントのスパイクが共有制限を枯渇させるのを防ぎます。Bはスパイク中の負荷を増やし、Cは次を防がず問題を移すだけで、Dはレート制限を変更しません。

**Q3.** 研究agentは数百のtool callをまたいで数時間実行されます。実行後半になると、既に実行した検索を繰り返し、コストが急増します。contextは主に古い検索結果です。どの方針が適切ですか？

- A) 古い結果を見えるよう、より大きなcontext windowを持つmodelへ移行する
- B) 1時間ごとにagentをゼロから再起動し、空のcontextで開始する
- C) effortを上げ、既に実行した検索をより慎重に推論させる
- D) context editingで古いtool結果を消去し、発見をpersistent memoryへ保持する

**解答: D。** 古いtool結果は不要な負荷であり、発見はトリミングされるtranscriptではなく永続memoryへ属します。Aは限界を先送りし、Bは進捗を捨て、Cは管理されなかったcontextを回復できません。

**Q4.** modelバージョン更新後、エラー率とレイテンシは変わらない一方、平均レスポンス長は30%減少し、ソースを引用した回答の割合は92%から71%へ低下しました。誰もアラートを受けませんでした。不足していた監視はどれですか？

- A) 複数リージョンからAPI endpointのuptimeを確認し、1分以内にオンコールへ通知する
- B) modelバージョン別のlength、citation rate、サンプル品質などの挙動ドリフトシグナル
- C) 各障害で完全なrequest bodyを含む、詳細なエラーlogging
- D) feature別の日次コストレポートをアシスタント担当チームへ送付

**解答: B。** この劣化ではエラーが発生しないため、バージョン変更前後を比較する挙動・品質指標だけが検出できます。AとCは発生しないエラーを監視し、Dは品質を測定しません。

**Q5.** サポート会話の約3%に、agentが誤った返金ポリシーを適用する障害があります。単一トレースからは説明できません。最も効率的な次の手順はどれですか？

- A) チームがパターンを認識するまで障害トレースを1件ずつ読む
- B) 次の障害が詳細を持つよう、全リクエストのloggingレベルを上げる
- C) 障害トレースと成功トレースをリージョン、ドキュメントバージョン、tool path、modelでグループ化する
- D) 障害の可能性が最も高い最新prompt変更を直ちにロールバックする

**解答: C。** 3%のシステム的問題はcohortには現れますが、個別トレースには現れません。Aはスケールせず、Bは分析なしに量を増やし、Dはデータで確認できる推測に基づきます。

**Q6.** promptリリースから20分後に顧客向けアシスタントで品質劣化が発生しました。トレースは新promptが原因を示唆しますが、正確な原因は不明です。最初に行うべきことはどれですか？

- A) 前のpromptバージョンへロールバックし、復旧を確認してユーザーへ状況を伝える
- B) 正確な原因が特定できるまで本番で新promptをデバッグする
- C) 1日分のトラフィックを待ち、劣化を高い確度で測定する
- D) チームのレビューが終わるまで全リクエストをfallback modelへ切り替える

**解答: A。** rollbackが可能ならサービスを先に復旧し、その後根本原因を特定して回帰eval caseへ追加します。Bは停止を延ばし、Cは既知の不良バージョンを継続し、Dは原因と無関係な変数を変更します。

**Q7.** チームのevalスイートは4か月間、すべてのリリースで99〜100%を記録して合格しています。ユーザーは新しく公開された機能に新種の障害を報告しています。スイートの問題はどれですか？

- A) 問題なし。4か月間ほぼ完璧なスコアは高品質を示す
- B) 合格閾値が高すぎ、丸めによって小さな劣化が隠れている
- C) judge modelが高性能すぎ、人間レビューより寛容に出力を採点する
- D) 飽和し、新機能のケースが不足しているため、品質を測定できない

**解答: D。** 常に合格し新機能のケースを持たないスイートは過去しか測定しません。難しいケースと新トラフィック由来のケースで更新します。Aは壊れた計器を信頼し、Bは閾値の役割を誤解し、Cはケースが問題なのに採点者のせいにします。

**Q8. (2つ選択)** チャット製品のユーザーはテキストが表示されるまで9秒待ちます。一方、同じmodelを使う下流pipelineは合計処理時間を短縮する必要があります。各ニーズに適切な変更はどの2つですか？

- A) pipelineでもレスポンスをstream化し、各ドキュメントをより早く完了させる
- B) chat製品でレスポンスをstream化し、ユーザーにテキストを早く表示する
- C) chat製品のeffortを上げ、待っただけの価値のある回答にする
- D) pipelineの独立tool callを逐次ではなく並列実行する
- E) コスト削減のためchat製品をMessage Batches APIへ移行する

**解答: BとD。** Streamingは待機ユーザーの体感レイテンシ（TTFT）を改善し、並列tool実行はpipelineの合計時間を短縮します。AはTTFTと合計時間を混同し、Cはchatをさらに遅くし、Eは待機ユーザーを非同期レーンへ移します。

**Q9.** 社内agentは受信した仕入先メールを読み、finance databaseを照会し、メールを送信できます。注入メールによって攻撃者へ請求書を送ることを最も直接的に防ぐ制御はどれですか？

- A) メール内の指示には決して従わないというsystem prompt rule
- B) agentが送信する全メールを毎朝financeチームがレビューするログ
- C) メールtoolの宛先allowlistまたは承認、ならびにこの仕入先のみへ絞ったdatabaseアクセス
- D) マルチステップ埋め込み指示を実行する可能性を下げる低effort設定

**解答: C。** agentはprivate data、untrusted input、external communicationを組み合わせています。送信経路とデータ範囲の決定論的制限がこの組み合わせを断ちます。Aは強制不能、Bは被害後の検知、Dは機能を取り除きません。

**Q10.** ある企業のCI agentは、pipelineのsecretsに保存された共有static API keyを使い、全リポジトリでClaude APIへ認証します。アイデンティティと監査を最も改善する変更はどれですか？

- A) 共有keyを毎週ローテーションし、新keyをリポジトリ所有者へ通知する
- B) workload identity federationを使い、各pipelineが固有の短期認証情報を取得する
- C) 暗号化して各リポジトリにkeyをcommitし、各チームが自分用コピーを持つ
- D) 各開発者に個人keyを発行し、CI jobをcommitterのkeyで実行する

**解答: B。** Federated identityはstatic secretをなくし、各workloadの行為をaudit logで帰属可能にします。Aは露出期間を短くするだけで共有identityを維持し、Cはsecretを配布し続け、Dは自動jobを個人に紐付けます。

**Q11.** platformチームはhuman reviewerがagent生成変更に追いつけないため、全pull requestでAIコードレビューを導入したい。正しいロールアウトはどれですか？

- A) agentが変更の大半を書くため、初日からAIレビューでmergeをブロックする
- B) レビュー対象コードがAIにより書かれたからhuman reviewを完全に置き換える
- C) 人が書いたpull requestだけAIレビューを使い、agent変更はテスト合格後にmergeする
- D) shadow modeで開始し、人のレビューと比較し、信頼性が証明された箇所だけゲートする

**解答: D。** AIレビューは同じpull requestでのhuman reviewとの校正によってゲート権限を得て、承認責任は人が持ちます。Aはエラー率を知らずゲートし、Bは所有権をなくし、Cは最も検証が必要な変更を除外します。

**Q12.** CIの夜間無人Claude Code jobは6時間のpipelineタイムアウトまで完走せず停止することがあり、一度は予想外の請求を発生させました。両方の問題に対応する設定はどれですか？

- A) 明示的なpermission modeとtoolリスト、支出予算、終了時の通知
- B) jobに完了時間を与えるためpipelineタイムアウトを延長する
- C) CI runnerで`bypassPermissions` modeを使い、tool callが承認待ちにならないようにする
- D) 毎晩jobを監視し、長時間実行時に手動停止するオンコール開発者を置く

**解答: A。** 無人実行の停止は、誰も回答できないpermission promptが原因になることが多く、予算がコスト暴走を制限します。Bは停止を長くするだけ、Cはコードへアクセスできるマシンで全安全チェックを外し、Dは無人実行の目的を失います。

## 6週間学習プラン

- **第1週: ベースライン。** 公式試験ガイドと無料のDeveloper - Professional準備コースを読む。[CCDV-Fガイド](../ccdv-f/guide.md)を前提知識として読み直し、25スキルに対する位置づけを確認する。
- **第2〜3週: 信頼性、オブザーバビリティ、評価。** 実行中agentにクラス別エラー処理とfallbackを構築する。trace、usageメトリクス、cache hit rateを追加する。3つのSLIとSLOを定義する。回帰スイートを作り、LLM judgeを人手ラベルに対して校正する。
- **第4週: セキュリティとコスト。** private data＋untrusted input＋external communicationの組み合わせでagentをレッドチームし、決定論的制御で発見事項を閉じる。タスクあたりコストをモデル化し、キャッシュ、ルーティング、effort変更をテストする。
- **第5週: フリート。** worktree上でClaude Code agentを並列実行し、permission modeと予算を持つ無人CI jobを設定し、架空の組織向けmanaged settingsを書く。
- **第6週: 校正。** 模擬試験を受け、ドメインごとにすべての不正解を復習する。前夜は本ガイドのPart IIIを見る。

## 試験前チェックリスト

- [ ] マルチエージェントトレースで失敗したハンドオフを特定し、ハンドオフ契約を設計できる
- [ ] 長時間agentをcheckpoint／resumeし、副作用を重複させない
- [ ] 本番データを使いworkflowとagentパターンの切替を判断できる
- [ ] context editing、compaction、memory、mid-conversation system messages、tool search、programmatic tool callingから選択できる
- [ ] 429、5xx、400、refusal、max_tokens、context stopを個別経路で処理する
- [ ] feature parityを尊重するcircuit breaker、degradation、fallbackを追加できる
- [ ] 制約となるスループット要因を特定し、batch、queue、quota、workspaceを使える
- [ ] prompt、model、MCP変更をrollback付きで段階的にロールアウトできる
- [ ] agentic searchまたはRAGを選び、グラウンディング障害を段階別に診断できる
- [ ] プライバシー制約内でtrace、usageメトリクス、cache hit rateをagentループへ計装できる
- [ ] LLM固有のSLIとSLOを定義し、model更新後のドリフトを検出できる
- [ ] サンプリングとfailure cohortsでシステム的問題を特定できる
- [ ] 障害をmodel output、harness、tool、dataへ切り分け、非決定的障害を再現できる
- [ ] 根本原因分析前にサービスを復旧し、インシデントをeval caseとmonitorへ変換できる
- [ ] release gateを設計し、contamination、saturation、coverage gapsを避ける
- [ ] judgeを校正し、inter-rater reliabilityを測定し、position biasを制御できる
- [ ] タスクに合うメトリクスでライブトラフィックの品質を測定できる
- [ ] フリートコストをモデル化し、routing、caching、batching、effort、tenant予算を選択できる
- [ ] TTFTとtotal latencyを区別し、適切なレバーを選択できる
- [ ] ガードレールを多層化し、false positiveとfalse negativeを調整できる
- [ ] private data＋untrusted input＋external communicationの組み合わせを決定論的に断ち切れる
- [ ] static keyをworkload identity federationへ置換し、agent行為を監査できる
- [ ] merge戦略を持つworktreeで並列コーディングagentを実行できる
- [ ] shadow modeと校正を経てAIコードレビューを導入できる
- [ ] permission、予算、checkpoint、エスカレーションを備えた無人実行を設定できる
- [ ] 組織全体のmanaged settings、MCP allowlist、テレメトリ、共有ガバナンスを設定できる
- [ ] 10の引っ掛けを理解し、複数選択では選択肢ごとに適用できる
- [ ] 2回以上の全長タイマー模擬試験を受け、すべての不正解を復習した

## リソース

**公式（無料）:**
- Anthropic Partner Academyの[Claude Certified Developer - Professional](https://anthropic-partners.skilljar.com/claude-certified-developer-professional-certification): 試験ガイド、無料準備コース、登録
- [Claude Developer Platform docs](https://platform.claude.com/docs)と[Claude Code docs](https://code.claude.com/docs)
- 公式ガイドで挙げられる[OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)と[NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)



---

*Anthropicとは提携していません。試験内容は2026年11月時点のプログラムを反映しており、Partner Academyが権威ある情報源です。*
