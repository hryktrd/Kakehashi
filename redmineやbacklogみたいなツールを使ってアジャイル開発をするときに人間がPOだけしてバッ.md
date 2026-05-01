<img src="https://r2cdn.perplexity.ai/pplx-full-logo-primary-dark%402x.png" style="height:64px;margin-right:32px"/>

# redmineやbacklogみたいなツールを使ってアジャイル開発をするときに人間がPOだけしてバックログを作成すればAIと対話してPBLができて作業、マージしてくれるようなエージェントを作りたい。競合はある？

はい、**競合はすでにあります**。ただし「Redmine/Backlog を PO の唯一の操作面にして、AI がチケット解釈→実装→PR→レビュー対応→マージまで回す」という形は、まだ完全に勝ち筋が固まっている市場ではなく、特に Backlog/Redmine 起点では差別化余地があります。[^1_1][^1_2][^1_3]

## 競合の全体像

今ある競合は大きく3系統です。1つ目は Devin のような「チケットを受けて実装し、PR まで進める」自律型コーディングエージェント、2つ目は OpenHands や SWE-agent のような OSS 系、3つ目は GitHub Copilot Cloud Agent のように GitHub 上でタスクや PR 修正を進めるタイプです。[^1_4][^1_3][^1_1]

一方で、Jira や Linear との連携はかなり進んでいますが、Redmine や Backlog を第一級の入口に据えたプロダクトは相対的に目立ちません。Linear は GitHub 連携で issue と PR、マージ状態を自動同期でき、Devin も Jira/Linear 系の統合が強みとして語られています。[^1_5][^1_6][^1_1]

## 主要競合

| 領域 | 競合 | 何ができるか | あなたの案との近さ |
| :-- | :-- | :-- | :-- |
| 自律実装SaaS | Devin | チケット起点で作業し、PR レビュー画面から merge や auto-merge まで扱える。[^1_2][^1_7] | 非常に近い |
| OSS 実装エージェント | OpenHands | GitHub issue を解決し、branch・commit・PR を作れる設計がある。[^1_3] | かなり近い |
| GitHub ネイティブ | GitHub Copilot Cloud Agent | GitHub 上でタスクを受けてバックグラウンド作業し、PR や merge conflict 修正まで支援する。[^1_4] | 部分的に近い |
| PM/Issue連携 | Linear + GitHub | issue と PR/commit/merge を双方向同期し、開発フローを自動化する。[^1_6] | 実装エージェントではなく基盤寄り |
| AIレビュー特化 | Graphite Agent / CodeRabbit 系 | PR レビュー高速化やレビュー自動化が中心で、バックログ起点の自律実装ではない。[^1_8] | 一部競合 |

## あなたの構想の差別化点

あなたの構想が強いのは、「人間は PO として backlog を切るだけ」で、AI 側が PBL 的にタスク分解して開発を進める運用モデルです。既存プロダクトの多くは GitHub issue や Jira/Linear を主戦場にしており、Redmine/Backlog を中心に据えた日本企業向けの実務導線はまだ空いている可能性があります。[^1_6][^1_3][^1_1]

特に日本企業では Backlog や Redmine が根強く、そこに GitHub/GitLab、CI、レビュー規約、承認フローをかぶせる形の「実務に寄った AI 開発代行」は刺さりやすいです。GitLab も 2026年時点で AI agent に structured access を与える方向を出しており、VCS 側はエージェント連携の受け皿が整ってきています。[^1_9]

## 競争上の注意点

強い競合は「コードを書くこと」よりも、「既存開発フローに溶け込むこと」で勝っています。Devin は PR ワークフロー内で merge/auto-merge まで扱え、Copilot Cloud Agent も merge conflict 修正や GitHub 起点の作業導線を強めています。[^1_2][^1_4]

なので、単なる coding agent だと埋もれやすいです。勝つなら「Backlog/Redmine の課題記述を仕様化」「受け入れ条件の不足検出」「安全なタスク分割」「CI 成功時のみ限定マージ」「レビューコメントへの再応答」までをひとつの業務オペレーションとして提供する必要があります。[^1_10][^1_11]

## 狙い目

狙い目は「AI ソフトウェアエンジニア」単体ではなく、「日本企業向けの backlog-to-merge orchestration」です。つまり競合は Devin や OpenHands そのものだけでなく、Jira/Linear + GitHub 連携基盤、PR レビュー自動化、CI/CD オートメーションの組み合わせ全体になります。[^1_8][^1_1][^1_6]

プロダクト仮説としては、

- PO は Backlog/Redmine に要求を書く
- AI が仕様不足を質問し、受け入れ条件を補完する
- AI が branch 作成、実装、テスト、PR 作成を行う
- レビュー指摘に再対応する
- ルールを満たしたら auto-merge する
この一連を標準化できると、既存競合より導入価値が見えやすいです。[^1_3][^1_2][^1_4]

次にやるなら、「競合マップ」と「MVP 機能一覧」を日本企業向け前提で切り分けますか？
<span style="display:none">[^1_12][^1_13][^1_14][^1_15][^1_16][^1_17][^1_18][^1_19][^1_20][^1_21][^1_22][^1_23][^1_24][^1_25][^1_26][^1_27][^1_28][^1_29][^1_30]</span>

<div align="center">⁂</div>

[^1_1]: https://toolhalla.ai/blog/devin-vs-openhands-vs-swe-agent-2026

[^1_2]: https://docs.devin.ai/work-with-devin/devin-review

[^1_3]: https://github.com/OpenHands/OpenHands/issues/5219

[^1_4]: https://www.youtube.com/watch?v=ws_3hiXLKjQ

[^1_5]: https://rightaichoice.com/compare/openhands-vs-devin

[^1_6]: https://linear.app/integrations/github

[^1_7]: https://docs.devin.ai/integrations/overview

[^1_8]: https://dev.to/heraldofsolace/the-6-best-ai-code-review-tools-for-pull-requests-in-2025-4n43

[^1_9]: https://about.gitlab.com/blog/give-your-ai-agent-direct-structured-gitlab-access-with-glab-cli/

[^1_10]: https://aipmtools.org/articles/best-ai-tools-agile-teams

[^1_11]: https://www.datacamp.com/tutorial/devin-ai-integrations-testing

[^1_12]: https://www.zo.computer/comparisons/best-ai-coding-agents

[^1_13]: https://dev.to/ed_dfreitas/github-copilot-alternatives-for-ai-code-review-1856

[^1_14]: https://www.verdent.ai/guides/alternatives/bolt.new-alternative

[^1_15]: https://www.augmentcode.com/tools/best-kiro-alternatives

[^1_16]: https://iret.media/156885

[^1_17]: https://www.linkedin.com/posts/michellesandford_softwareengineering-githubcopilot-productivity-activity-7434401914731245569-vO2Y

[^1_18]: https://www.larksuite.com/en_us/blog/redmine-alternatives

[^1_19]: https://www.linkedin.com/posts/ianwarn_building-github-for-product-management-how-activity-7435349098779529242-qGZN

[^1_20]: https://aidevstart.com/blog/autonomous-coding-agents

[^1_21]: https://note.com/kakup/n/nbabc5e334172

[^1_22]: https://linear.app/docs/github-integration

[^1_23]: https://dev.to/steliosot/pr-github-actions-updates-now-synced-with-linear-55m6

[^1_24]: https://qiita.com/kokohei39/items/6fd126eee9590a1f8b9a

[^1_25]: https://github.blog/changelog/2026-02-19-pull-request-throughput-and-time-to-merge-available-in-copilot-usage-metrics-api/

[^1_26]: https://qodo-merge-docs.qodo.ai/core-abilities/fetching_ticket_context/?h=linear

[^1_27]: https://www.reddit.com/r/AI_Agents/comments/1k10tnm/assign_ticket_to_agent_and_get_an_open_pr/

[^1_28]: https://tech.nri-net.com/entry/delegate_to_ai_with_github_copilot

[^1_29]: https://cognition.ai/blog/devin-101-automatic-pr-reviews-with-the-devin-api

[^1_30]: https://zenn.dev/itaosan/articles/43742985318a21


---

# はい、日本企業向けMVP機能一覧と競合マップの案が欲しいです

はい。日本企業向けに寄せるなら、MVP は「高機能」より「既存運用に安全に乗ること」を優先した方が通りやすいです。Backlog は課題・担当・期限・ガント・権限管理を備えた日本で強いプロジェクト管理基盤で、Redmine も tracker・status・workflow・custom field を柔軟に組めるため、最初はそれらの既存運用を壊さず GitHub/GitLab 側とつなぐ設計が合います。[^2_1][^2_2][^2_3][^2_4]

## MVP機能一覧

MVP の中核は「課題を受けて安全に draft PR まで出す」ことです。OpenHands の Issue Resolver も、issue を解決して draft PR か branch を作り、結果を issue に返す流れを採っており、この単位は市場的にも自然です。[^2_5]

**MVP Phase 1**

- Backlog/Redmine 課題取り込み、タイトル・説明・コメント・添付リンク・担当者・優先度を取得する。[^2_6][^2_3][^2_1]
- 課題を AI 向け実装指示に変換、未記載の受け入れ条件や曖昧点を自動抽出する。
- GitHub/GitLab で branch 作成、実装、テスト実行、draft PR 作成まで自動化する。[^2_7][^2_5]
- PR と元課題を相互リンクし、課題側に「実装中／PR作成済み／失敗」を自動反映する。[^2_8][^2_5]
- 失敗時は「人間確認待ち」に戻し、勝手に本番マージしない。

**MVP Phase 2**

- PR レビューコメントへの再修正ループ、再テスト、再 push を自動化する。[^2_9][^2_10]
- merge conflict を検知し、AI が rebase/修正候補を出す。GitHub では Copilot cloud agent も conflict 解消と再 push を打ち出しています。[^2_11][^2_9]
- Redmine tracker / status / custom field、Backlog の種別・状態・担当ルールに合わせたワークフロー分岐を持つ。[^2_3][^2_4][^2_6]
- 監査ログ、実行履歴、誰が何を承認したかを残す。日本企業では説明責任が特に重要です。


## 日本企業向けの必須要件

日本向けでは、単なる AI 実装力よりも「承認フロー」と「運用ガードレール」が重要です。Redmine は role-based access control、workflow、custom field を強く持ち、Backlog も権限管理や進捗可視化を前提にしているため、AI もその制約下で動くべきです。[^2_2][^2_4][^2_3]

優先すべき非機能要件は次の通りです。

- 人間承認つきマージ、初期は auto-merge なし。
- チケット種別で実行可否を制御、例: Bug/Task のみ自動、インフラ変更や認証変更は除外。[^2_4]
- セキュアな認証情報管理、Devin も integrations と secrets manager を前提にしています。[^2_12][^2_7]
- 日本語の課題文に強い要約・仕様化、Backlog は非エンジニアも使う前提のため、自然文のばらつき吸収が重要です。[^2_1]


## 競合マップ案

競合は「AI 実装エージェント」と「課題・PR 同期基盤」に分けて見ると整理しやすいです。Devin は GitHub・Slack・Jira などのネイティブ連携を持つ自律型の上位競合で、OpenHands は OSS で issue から draft PR まで持っていける実装競合、Linear は issue と PR/merge の同期基盤として強いです。[^2_7][^2_12][^2_5][^2_8]


| 競合群 | 代表例 | 強み | 弱み | あなたの狙い目 |
| :-- | :-- | :-- | :-- | :-- |
| 自律型AI実装 | Devin | 既存ツール連携、PR 作成、レビュー/統合の完成度が高い。[^2_10][^2_7] | Jira/GitHub 前提が強く、日本企業の Backlog/Redmine 特化ではない。[^2_7] | Backlog/Redmine 起点、国内運用フロー特化 |
| OSS実装エージェント | OpenHands | issue から draft PR まで作れる、GitHub/GitLab/Azure DevOps 対応の柔軟性がある。[^2_5] | 導入と運用設計はユーザー側負担が大きい | 日本企業向けに安全設計込みで提供 |
| GitHubネイティブ | Copilot cloud agent | GitHub 上で merge conflict 修正や cloud 実行が強い。[^2_9][^2_11] | backlog 管理ツールが主戦場ではない | 課題管理起点のオーケストレーション |
| 課題同期基盤 | Linear + GitHub | PR/commit/merge に応じて issue 状態を自動同期できる。[^2_8] | 自分で実装する AI エージェントではない | 「同期 + 実装 + 承認」の一体化 |
| PMツール内AI | Backlog AI Assistant | 課題やドキュメントの要約、進捗可視化に強い。[^2_6] | 実装・PR・merge の自律実行は主目的ではない | 要約ではなく backlog-to-merge 実行 |

## 推奨するMVPの切り方

最初の商用仮説としては、**Backlog 連携を先行**し、Redmine は2本目が良いです。Backlog は日本での認知が高く、クラウド SaaS として導入しやすく、機能も課題・権限・進捗可視化にまとまっているため、営業上の説明がしやすいです。[^2_2][^2_6][^2_1]

MVP の売り文句は次の形がわかりやすいです。

- 「PO は Backlog に課題を書く」
- 「AI が不明点を質問し、実装して draft PR を出す」
- 「人間がレビューして承認したものだけ merge する」
この形なら、既存の Backlog/Redmine 運用を尊重しつつ、Devin や OpenHands と正面衝突せずに “日本企業向け backlog-to-merge orchestration” として位置付けられます。[^2_5][^2_1][^2_7]

次に進めるなら、「MVP画面一覧」と「料金プラン仮説」まで落としますか？
<span style="display:none">[^2_13][^2_14][^2_15][^2_16][^2_17][^2_18][^2_19][^2_20][^2_21][^2_22][^2_23][^2_24][^2_25][^2_26][^2_27][^2_28][^2_29][^2_30][^2_31]</span>

<div align="center">⁂</div>

[^2_1]: https://backlog.com/ja/

[^2_2]: https://backlog.com/ja/scene/project-management/

[^2_3]: https://www.redmine.org

[^2_4]: https://www.redmine.org/projects/redmine/wiki/redmineissuetrackingsetup

[^2_5]: https://github.com/All-Hands-AI/OpenHands/blob/main/openhands/resolver/README.md

[^2_6]: https://backlog.com/ja/function/

[^2_7]: https://docs.devin.ai/integrations/overview

[^2_8]: https://linear.app/integrations/github

[^2_9]: https://github.blog/changelog/2026-03-26-ask-copilot-to-resolve-merge-conflicts-on-pull-requests/

[^2_10]: https://docs.devin.ai/work-with-devin/devin-review

[^2_11]: https://github.blog/changelog/2026-04-13-fix-merge-conflicts-in-three-clicks-with-copilot-cloud-agent/

[^2_12]: https://docs.devin.ai/ja/integrations/overview

[^2_13]: https://backlog.com/ja/blog/project-management/

[^2_14]: https://nulab.com/ja/

[^2_15]: https://www.redmineflux.com/how-to-set-up-redmine-issue-tracking/

[^2_16]: https://backlog.com/ja/pricing/

[^2_17]: https://en.wikipedia.org/wiki/Redmine

[^2_18]: https://backlog.com/ja/project-management-guide/

[^2_19]: https://www.flaex.ai/blog/revolutionizing-software-engineering-with-devin

[^2_20]: https://prtimes.jp/main/html/rd/p/000000565.000025423.html

[^2_21]: https://zenn.dev/itaosan/articles/43742985318a21

[^2_22]: https://qiita.com/kokohei39/items/6fd126eee9590a1f8b9a

[^2_23]: https://qiita.com/kotauchisunsun/items/f273da34ee9e40407af8

[^2_24]: https://www.interpark.co.jp/dev/p0542.htm

[^2_25]: https://libraries.io/npm/linear-github-cli

[^2_26]: https://wp-kyoto.net/run-github-actions-for-updating-code-with-openhands

[^2_27]: https://www.youtube.com/watch?v=ws_3hiXLKjQ

[^2_28]: https://note.com/toriten_226yen/n/n0e22f51faba7

[^2_29]: https://github.com/orgs/community/discussions/185521

[^2_30]: https://dev.to/steliosot/pr-github-actions-updates-now-synced-with-linear-55m6

[^2_31]: https://zenn.dev/sunwood_ai_labs/articles/openhands-github-action-automation-guide


---

# MVP画面一覧の案を出してほしいです

はい。MVP画面は多くしすぎず、**「管理者が導入できる」「POが課題を流せる」「開発者が止められる」** の3役割をカバーする 6〜8 画面に絞るのがよいです。Backlog は権限制御や閲覧専用に近い制限設定を持ち、Redmine も workflow・custom field・role 単位の制御が強いので、あなたのプロダクト側も「誰がどこまで承認できるか」が見える画面構成にするのが日本企業向きです。[^3_1][^3_2][^3_3][^3_4]

## 画面構成案

まずは次の 7 画面で十分です。Devin もセッション監視画面と PR review 画面を持っており、運用では「一覧」と「個票」と「設定」が中心になります。[^3_5][^3_6]

1. ダッシュボード
2. 課題キュー一覧
3. 課題実行詳細
4. PR / レビュー一覧
5. 承認センター
6. 連携・ポリシー設定
7. 監査ログ / 実行履歴

## 1. ダッシュボード

この画面は管理者と EM 向けで、全体の稼働状況を一目で把握するための入口です。Backlog でも進捗の可視化が重視されているので、MVP でも「いま何件が AI 実行中か」「何件が人間承認待ちか」「失敗がどこで止まっているか」を最初に見せるのが自然です。[^3_7][^3_8]

表示項目案:

- 実行中件数、承認待ち件数、失敗件数、今日のPR作成数
- 課題ソース別件数、Backlog / Redmine / GitHub
- ステータス別パイプライン、受付→仕様確認→実装→PR→レビュー→承認待ち→完了
- 直近アラート、CI失敗、権限不足、merge conflict


## 2. 課題キュー一覧

これは PO や TL が最も触る画面で、「どの課題を AI に流すか」を選ぶ場所です。Backlog/Redmine の課題データをそのまま持ち込むのではなく、AI 実行可否の判定列を追加するのが重要です。[^3_9][^3_10][^3_11]

主な列:

- 課題ID、件名、プロジェクト、種別、優先度、担当者
- 要件充足度、AI実行可/不可、危険度、推定変更範囲
- 最新実行状態、最終更新、関連PR
- 一括操作、実行開始、下書き化、保留、担当変更


## 3. 課題実行詳細

ここが実質のコア画面です。1課題に対して、AI が何を理解し、何を質問し、どの plan で実装しようとしているかを人間が確認します。Redmine は custom field や workflow で状態に応じた必須項目制御ができるため、この画面でも「受け入れ条件」「影響範囲」「安全性チェック」を明示的に持たせると相性が良いです。[^3_3][^3_4]

タブ構成案:

- 概要、元課題本文、コメント、添付リンク
- AI解釈、目的、対象ファイル候補、受け入れ条件、未解決質問
- 実行計画、branch名、想定差分、テスト計画
- 実行ログ、コマンド、生成物、失敗理由
- 承認履歴、誰が開始・停止・承認したか


## 4. PR / レビュー一覧

この画面は「AI が出した成果物の棚」です。Devin Review も open PR をカテゴリごとに見せ、レビュー thread の状態を追えるようにしているので、同様に AI 生成 PR を一覧管理できると運用が安定します。[^3_6][^3_12]

一覧項目案:

- PRタイトル、リポジトリ、元課題、作者、CI状態、レビュー状態
- botレビュー指摘数、人間レビュー指摘数、更新待ち
- merge conflict の有無
- 承認済み / 差し戻し / 再実行待ち の状態


## 5. 承認センター

日本企業向けではこの画面がかなり重要です。MVP でも「誰が最終的に Go を出すか」が曖昧だと導入されにくいため、マージ承認や再実行承認を一箇所に集めるべきです。[^3_2][^3_3]

ここで扱う承認:

- AI実行開始承認、危険度が高い課題だけ
- PR作成後の人間レビュー必須承認
- main / release ブランチへの merge 承認
- 本番影響あり変更の二段承認
- 権限不足時の管理者エスカレーション


## 6. 連携・ポリシー設定

この画面は初期導入担当向けです。Devin も integrations overview を持っており、接続先と secrets 管理が導入上の基本になるので、MVP でもここは外せません。[^3_13][^3_14]

設定カテゴリ案:

- 連携先、Backlog、Redmine、GitHub、GitLab、Slack
- 認証情報、API token、repo 権限、Webhook 状態
- 実行ポリシー、対象 tracker/種別、対象ブランチ、禁止ディレクトリ
- マージポリシー、CI成功必須、人間承認必須、auto-merge 可否
- AIポリシー、使用モデル、コスト上限、再試行回数、タイムアウト


## 7. 監査ログ / 実行履歴

B2B では後から説明できることが大切です。特に「なぜこの PR が作られたか」「なぜこの課題は却下されたか」を残しておくと、情シス・監査・管理職への説明がしやすくなります。[^3_5][^3_13]

表示内容案:

- いつ、誰が、どの課題に対して何を実行したか
- AI が参照した入力、課題本文、コメント、関連PR
- 生成した branch、commit、PR、レビュー応答
- 失敗理由、権限エラー、CI失敗、レビュー差し戻し
- 承認イベント、開始承認、merge承認、停止指示


## 役割別の使い分け

MVP では role を 3 つに絞ると分かりやすいです。Backlog も管理者・メンバー・ゲスト系の権限制御を前提にしているので、あなたの製品でも role と画面権限を対応づけると説明しやすいです。[^3_1][^3_2]

- 管理者: ダッシュボード、設定、監査ログ、承認センター
- PO / PM: 課題キュー一覧、課題実行詳細、PR一覧の閲覧
- 開発者 / レビュアー: PR一覧、課題実行詳細、承認センターの一部


## 最初のUI優先順位

最初に作るべき順番は次です。これなら MVP として最短で「課題から draft PR まで」を見せられます。

1. 課題キュー一覧
2. 課題実行詳細
3. PR / レビュー一覧
4. 連携・ポリシー設定
5. ダッシュボード
6. 承認センター
7. 監査ログ

この順なら、最初のデモでも「Backlog/Redmine 課題を取り込んで、AI が動いて、PR ができて、人間が止められる」という価値が見せやすいです。[^3_10][^3_15][^3_7]

必要なら次に、この 7 画面それぞれについて

- ワイヤーフレーム項目
- URL設計
- 左メニュー構成
- 画面遷移図
まで落として出せます。
<span style="display:none">[^3_16][^3_17][^3_18][^3_19][^3_20][^3_21][^3_22][^3_23]</span>

<div align="center">⁂</div>

[^3_1]: https://community.nulab.com/t/managing-users-further-restrict-user-permissions/423

[^3_2]: https://nulab.com/learn/project-management/project-safe-user-privilege-basics-every-administrator-know/

[^3_3]: https://www.redmine.org/issues/21639

[^3_4]: https://www.mintlify.com/redmine/redmine/admin/custom-fields

[^3_5]: https://cognition.ai/blog/devin-101-automatic-pr-reviews-with-the-devin-api

[^3_6]: https://docs.devin.ai/work-with-devin/devin-review

[^3_7]: https://backlog.com/ja/

[^3_8]: https://backlog.com/ja/scene/project-management/

[^3_9]: https://backlog.com/ja/function/

[^3_10]: https://www.redmine.org

[^3_11]: https://www.redmine.org/projects/redmine/wiki/redmineissuetrackingsetup

[^3_12]: https://zenn.dev/rescuenow/articles/5e52e85adfaac3

[^3_13]: https://docs.devin.ai/integrations/overview

[^3_14]: https://docs.devin.ai/ja/integrations/overview

[^3_15]: https://github.com/All-Hands-AI/OpenHands/blob/main/openhands/resolver/README.md

[^3_16]: https://support-ja.backlog.com/hc/ja/articles/360035643434-ユーザーの権限

[^3_17]: https://community.atlassian.com/forums/Jira-questions/Cannot-view-some-tasks-in-Gantt-Chart-Showing-up-only-as-quot/qaq-p/873477

[^3_18]: https://support.atlassian.com/jira/kb/unable-to-create-an-issue-from-the-backlog-however-the-create-button-at-the-top-functions-correctly/

[^3_19]: https://www.redmineup.com/pages/blog/how-to-personalize-your-redmine-custom-fields

[^3_20]: https://support.teamgantt.com/article/5-permissions/

[^3_21]: https://docs.ricksoft-inc.com/wbs-gantt-chart-for-jira-cloud/error-occurs-when-updating-restricted-issues-in-te

[^3_22]: https://www.redmine.org/issues/1171

[^3_23]: https://ricksoft-support.atlassian.net/wiki/spaces/WGFJKB/pages/4549738552/Error+Occurs+When+Updating+Restricted+Issues+in+Team-Managed+Projects+You+do+not+have+enough+permissions+to+edit+issues


---

# claude codeに渡せる要件定義を作って

ollama-controle-planeでこのエージェント用モデルをインストールしようと思うけどRTX5060Ti16GBを最大限に活かすにはどれがいい？

はい。Claude Code にそのまま渡しやすい形で、**要件定義ドラフト**と、RTX 5060 Ti 16GB 向けの**推奨モデル構成**をまとめます。結論から言うと、あなたの用途では常用の主力は `qwen2.5-coder:14b` クラス、上位検証用に `Qwen3-Coder-30B` の軽量 quant を併用するのが最も現実的です。[^4_1][^4_2]

## モデル選定

RTX 5060 Ti 16GB では、Qwen3-Coder 30B 系は動作自体は可能でも 16GB 向けには軽量 quant と短めの context が推奨されており、Ollama 上の Unsloth 版でも 16GB なら `UD-IQ3_XXS` と context 8192 が推奨されています。[^4_1]
一方で `qwen2.5-coder:14b` は Ollama 公式ライブラリにあり、コード生成・コード修正・コード推論向けとして案内されているため、日常の実装エージェントにはこちらの方が安定しやすいです。[^4_2]

おすすめは次の3段構成です。

- **標準実装モデル**: `qwen2.5-coder:14b`、速度と品質のバランスが良い。[^4_2]
- **軽量サブモデル**: `gemma3:12b`、要約・分類・日本語質問応答や軽作業の分担向きで、12B は 16GB クラスで現実的です。[^4_3][^4_4]
- **上位検証モデル**: `Qwen3-Coder-30B-A3B` の 16GB 向け quant、複雑な多ファイル変更や難しい修正だけに使う。常用にすると context と速度が厳しくなりやすいです。[^4_5][^4_1]

実務的には、

- 課題理解、仕様不足抽出、ラベル付け → `gemma3:12b` または 7B〜12B 級
- 実装、修正、テストコード生成 → `qwen2.5-coder:14b`
- 難ケースの再実行、設計込みの重い修正 → `Qwen3-Coder-30B` 軽量 quant
のルーティングが合っています。あなたは Python 製の Supervisor を作る前提なので、この分業は実装しやすいです。[^4_1][^4_2]


## Ollama推奨構成

常用ならまずこの順で入れるのが無難です。[^4_4][^4_2]

- `ollama run qwen2.5-coder:14b`[^4_2]
- `ollama run gemma3:12b`[^4_4]

Qwen3-Coder 30B を試すなら、Ollama 上の Unsloth 版では 16GB 向けに `UD-IQ3_XXS` が案内されています。16GB では context 8192 推奨なので、Claude Code 風の長文コンテキスト常用には向かず、「難問だけ投げる補助モデル」と考えるのが安全です。[^4_5][^4_1]

## Claude Code向け要件定義

以下は、そのまま `docs/product-requirements.md` や `docs/mvp-scope.md` に置ける粒度の初稿です。

### 概要

本プロダクトは、Backlog または Redmine で管理される課題を起点に、AI エージェントが課題解釈、実装、テスト、Pull Request 作成、レビュー対応補助までを行う B2B 向け開発支援システムである。人間は主に Product Owner と Reviewer の役割を担い、AI は安全なポリシーの範囲で backlog-to-merge ワークフローを実行する。[^4_6][^4_7][^4_8]

初期ターゲットは日本企業の開発チームであり、既存の Backlog/Redmine 運用、GitHub/GitLab、CI、レビュー承認フローを壊さずに導入できることを重視する。[^4_7][^4_9][^4_6]

### 目的

- PO が作成した課題を元に、AI が実装可能な単位まで具体化する。
- AI が branch 作成、実装、テスト、draft PR 作成まで実行する。
- 人間レビューと承認を前提に、安全に開発速度を上げる。
- 日本企業向けに、監査ログ、権限、承認、失敗時停止を重視する。[^4_10][^4_11]


### 非目的

- 初期 MVP では本番自動デプロイは行わない。
- 初期 MVP では auto-merge を必須機能にしない。
- AI が課題管理ツールの運用ルールを無視して状態変更することは許可しない。
- 初期 MVP では複数課題を横断した大規模設計変更を自動化しない。


### 想定ユーザー

- 管理者: 連携設定、実行ポリシー設定、監査ログ確認
- PO / PM: 課題の作成、AI 実行開始、曖昧要件への回答
- 開発者 / Reviewer: PR 確認、差し戻し、承認
この区分は日本企業の権限制御に合わせやすく、Backlog/Redmine の権限モデルとも整合しやすい。[^4_12][^4_7]


### ユースケース

1. PO が Backlog/Redmine に課題を登録する。
2. 本システムが課題を取得し、実装可否と不足要件を判定する。
3. 不足があれば PO に質問を返す。
4. 実装可能なら AI が branch を切り、コード修正とテストを行う。
5. AI が draft PR を作成し、元課題にリンクを返す。[^4_8][^4_13]
6. Reviewer が PR を確認し、必要なら差し戻す。
7. AI はレビュー指摘に再対応する。Devin や Copilot も PR レビューや conflict 修正を重視しているため、ここは競争上重要である。[^4_14][^4_15]

### 機能要件

**課題連携**

- Backlog API 連携、課題一覧取得、課題詳細取得、コメント取得、状態同期。[^4_16][^4_6]
- Redmine API 連携、issue、tracker、status、custom field の取得と反映。[^4_17][^4_7]
- 元課題と PR の相互リンク。

**AI 実行**

- 課題本文から実装指示を生成。
- 受け入れ条件、不足要件、リスク、影響範囲の抽出。
- Git worktree または branch 単位の実行環境確保。
- 実装、テスト、lint、差分要約の生成。
- draft PR 作成。

**レビュー支援**

- レビューコメントの収集。
- コメントごとの差分再生成。
- merge conflict 検知と解消案提示。[^4_15][^4_18]

**承認と安全制御**

- 高リスク変更は人間承認が必要。
- 認証、決済、インフラ、DB migration はデフォルトで要承認。
- CI 失敗時は自動停止。
- secrets は外部管理し、モデルには最小権限で渡す。[^4_10]

**監査**

- 誰がいつ実行したか。
- どの課題からどの branch / PR が作られたか。
- AI の計画、使用モデル、失敗理由、承認履歴を保存する。


### 非機能要件

- API/Worker/Supervisor は Python で実装する。
- モデル実行基盤は `ollama-control-plane` を利用し、モデル配布・ルーティング・利用制限を一元管理する。
- ローカルモデルは用途別に切り替え可能であること。
- すべての重要操作は監査ログに残す。
- UI は日本語を第一言語とする。
- 初期は単一組織・複数プロジェクト対応。
- タイムアウト、再試行、ジョブキャンセルを備える。


### 画面要件

- ダッシュボード
- 課題キュー一覧
- 課題実行詳細
- PR / レビュー一覧
- 承認センター
- 連携・ポリシー設定
- 監査ログ / 実行履歴

これは先ほどの MVP 画面案と対応する。[^4_19][^4_14]

### システム構成

- **Web API / UI**: FastAPI + React など
- **Supervisor**: Python、ジョブ分解、モデル選択、実行制御
- **Model Gateway**: ollama-control-plane
- **Workers**: Git 操作、テスト実行、PR 作成、コメント反映
- **Connectors**: Backlog、Redmine、GitHub、GitLab、Slack
- **Storage**: PostgreSQL、監査ログ、ジョブ状態、実行結果


### モデル戦略

- Classifier / Planner: `gemma3:12b`
- Coder default: `qwen2.5-coder:14b`
- Hard task fallback: `Qwen3-Coder-30B` 軽量 quant
この構成は 16GB VRAM 制約下での実用性と性能のバランスを取りやすい。[^4_1][^4_4][^4_2]


### 受け入れ基準

- Backlog または Redmine の課題 1 件から draft PR を自動作成できる。
- 失敗時に課題詳細画面で理由が見える。
- PR と元課題が相互にリンクされる。
- 人間承認なしでは main に merge されない。
- 監査ログから実行履歴を追跡できる。
- モデルを `ollama-control-plane` 経由で差し替え可能である。


## 実装方針

あなたの既存方針と合わせると、まずは **Python Supervisor + mcp-subagents/既存ルーター活用 + ollama-control-plane 接続** が最短です。[^4_20][^4_21]
最初の MVP では、Backlog 先行、GitHub 先行、`qwen2.5-coder:14b` を主力にして、30B は fallback のみ、という設計が失敗しにくいです。[^4_6][^4_1][^4_2]

次に必要なら、上の要件定義をそのまま使える形で

- `CLAUDE.md`
- `docs/INDEX.md`
- `docs/product-requirements.md`
- `docs/architecture.md`
の4ファイル構成に整えて出します。
<span style="display:none">[^4_22][^4_23][^4_24][^4_25][^4_26][^4_27][^4_28][^4_29][^4_30][^4_31][^4_32][^4_33][^4_34][^4_35][^4_36][^4_37][^4_38][^4_39][^4_40][^4_41][^4_42][^4_43][^4_44]</span>

<div align="center">⁂</div>

[^4_1]: https://ollama.com/danielsheep/Qwen3-Coder-30B-A3B-Instruct-1M-Unsloth

[^4_2]: https://ollama.com/library/qwen2.5-coder:14b

[^4_3]: https://saiteki-ai.com/basics/ai-tool/ollama/ollama-gemma/

[^4_4]: https://ollama.com/library/gemma3:12b

[^4_5]: https://qiita.com/dokoka/items/606be036d409fe986481

[^4_6]: https://backlog.com/ja/

[^4_7]: https://www.redmine.org

[^4_8]: https://github.com/All-Hands-AI/OpenHands/blob/main/openhands/resolver/README.md

[^4_9]: https://backlog.com/ja/scene/project-management/

[^4_10]: https://docs.devin.ai/integrations/overview

[^4_11]: https://nulab.com/learn/project-management/project-safe-user-privilege-basics-every-administrator-know/

[^4_12]: https://support-ja.backlog.com/hc/ja/articles/360035643434-ユーザーの権限

[^4_13]: https://linear.app/integrations/github

[^4_14]: https://docs.devin.ai/work-with-devin/devin-review

[^4_15]: https://github.blog/changelog/2026-03-26-ask-copilot-to-resolve-merge-conflicts-on-pull-requests/

[^4_16]: https://backlog.com/ja/function/

[^4_17]: https://www.redmine.org/projects/redmine/wiki/redmineissuetrackingsetup

[^4_18]: https://github.blog/changelog/2026-04-13-fix-merge-conflicts-in-three-clicks-with-copilot-cloud-agent/

[^4_19]: https://cognition.ai/blog/devin-101-automatic-pr-reviews-with-the-devin-api

[^4_20]: https://www.perplexity.ai/search/4939ef52-3f01-49e4-9959-5f05070bab23

[^4_21]: https://www.perplexity.ai/search/d2865487-7487-467f-ad98-fae9dc0bbfe1

[^4_22]: https://www.youtube.com/watch?v=BT6C16QKnpw

[^4_23]: https://www.reddit.com/r/LocalLLaMA/comments/1mvts3i/2x_rtx_5060ti_16gb_inference_benchmarks_in_ollama/

[^4_24]: https://craftrigs.com/guides/best-llm-rtx-5060-ti-16gb-2026/

[^4_25]: https://www.youtube.com/watch?v=sCc-y4LXfHs

[^4_26]: https://openclawradar.com/article/rtx-5060-ti-16gb-local-llm-benchmarks-30b-models-still-lead-coding

[^4_27]: https://www.runaiathome.com/de/model/qwen3-coder-30b/

[^4_28]: https://localaimaster.com/blog/ollama-model-ram-vram-table

[^4_29]: https://qiita.com/dokoka/items/ed239dff33fc34fb2d43

[^4_30]: https://www.arsturn.com/blog/running-qwen3-coder-30b-at-full-context-memory-requirements-performance-tips

[^4_31]: https://www.compute-market.com/blog/rtx-5060-local-ai-review-2026

[^4_32]: https://ollama.com/danielsheep/Qwen3-Coder-30B-A3B-Instruct-1M-Unsloth:UD-Q5_K_XL

[^4_33]: https://github.com/ollama/ollama/issues/9678

[^4_34]: https://apxml.com/posts/best-local-llms-for-every-nvidia-rtx-50-series-gpu

[^4_35]: https://ollama.com/library/qwen3-coder:30b

[^4_36]: https://www.glukhov.org/ja/llm-performance/benchmarks/choosing-best-llm-for-ollama-on-16gb-vram-gpu/

[^4_37]: https://localllm.in/blog/ollama-vram-requirements-for-local-llms

[^4_38]: https://insiderllm.com/guides/qwen3-complete-guide/

[^4_39]: https://ollama.com/bsahane/gemma3:12b

[^4_40]: https://localaimaster.com/blog/qwen-3-local-setup-guide

[^4_41]: https://ollama.com/huihui_ai/qwen2.5-coder-abliterate:14b-instruct

[^4_42]: https://ollama.com/mannix/qwen2.5-coder:14b-iq4_xs

[^4_43]: https://note.com/catap_art3d/n/n5b2478ce9c4f

[^4_44]: https://ollama.com/library/qwen2.5:14b


---

# CLAUDE.md

## Project

Backlog / Redmine を起点に、AI エージェントが課題解釈、実装、テスト、Pull Request 作成、レビュー対応補助までを行う日本企業向け backlog-to-merge orchestration プロダクト。[^5_1][^5_2][^5_3]

## Goal

- PO が課題を作成するだけで、AI が実装可能な単位まで具体化する。[^5_4][^5_1]
- AI が branch 作成、実装、テスト、draft PR 作成まで実行する。[^5_3]
- 人間承認を前提に、安全にレビューとマージ手前までを自動化する。[^5_5][^5_6]


## Non-Goals

- 初期 MVP では本番自動デプロイは行わない。
- 初期 MVP では main ブランチへの完全自動 merge を必須にしない。
- 初期 MVP では複数課題をまたぐ大規模設計変更は扱わない。


## Primary Users

- 管理者: 連携設定、ポリシー設定、監査確認。[^5_2][^5_7]
- PO / PM: 課題作成、AI 実行開始、要件質問への回答。[^5_1]
- 開発者 / Reviewer: PR 確認、差し戻し、承認。[^5_5]


## MVP Scope

1. Backlog または Redmine から課題を取得する。[^5_2][^5_1]
2. 課題本文、コメント、属性から AI 実装指示を生成する。
3. 不足要件や曖昧点を抽出し、PO に返す。
4. GitHub または GitLab に branch を作成し、実装、テスト、lint を実行する。[^5_8][^5_3]
5. draft PR を作成し、元課題と相互リンクする。[^5_9][^5_3]
6. レビューコメントを取り込み、再修正を行う。[^5_6][^5_5]
7. すべての実行と承認を監査ログに残す。[^5_8]

## System Shape

- Python 製 Supervisor が全体制御を担う。
- ollama-control-plane をモデル実行基盤として利用し、モデルの配布、選択、制限を一元管理する。
- Connectors は Backlog、Redmine、GitHub、GitLab、Slack を対象とする。[^5_1][^5_2][^5_8]


## Recommended Local Models

- Planner / Classifier: gemma3:12b。[^5_10]
- Default Coder: qwen2.5-coder:14b。[^5_11]
- Hard-task Fallback: Qwen3-Coder-30B の 16GB 向け軽量 quant。[^5_12]


## Constraints

- 日本語 UI を前提とする。
- 重要操作はすべて監査可能であること。[^5_8]
- 高リスク変更は人間承認必須とする。
- secrets は最小権限で管理する。[^5_8]


## Deliverables Expected From Claude Code

- docs/architecture.md に基づく実装計画。
- API、Worker、Connector、UI の最小構成。
- 監査ログとジョブ状態を持つ永続化設計。
- MVP デモで「課題 1 件から draft PR 作成」まで確認できること。 不足要件、曖昧点、リスクを抽出できること。[^5_3]
- AI 実行可否を判定できること。


### 3. Execution

- Git branch または worktree を作成できること。
- ローカルまたは隔離環境で実装、テスト、lint を実行できること。
- 実行ログ、生成差分、失敗理由を保存できること。


### 4. Pull Request Automation

- GitHub または GitLab に draft PR を作成できること。[^5_3][^5_8]
- PR に課題ID、要約、変更点、テスト結果を記載できること。
- 元課題に PR URL と状態を反映できること。[^5_9]


### 5. Review Handling

- PR コメントやレビュー指摘を取得できること。[^5_5]
- AI が指摘内容を解釈し、再修正を実行できること。
- merge conflict を検知し、解消案または再実行要求を出せること。[^5_13][^5_6]


### 6. Approval and Safety

- 高リスク変更を自動判定し、人間承認を要求できること。
- 認証、決済、インフラ、DB migration を要承認カテゴリとして扱えること。
- CI 失敗時に自動停止できること。
- 実行停止、再実行、手動引き継ぎができること。


### 7. Auditability

- 誰が、いつ、どの課題に対して何を実行したか記録できること。
- 生成した branch、commit、PR、レビュー応答を追跡できること。
- 承認履歴と失敗理由を保管できること。[^5_8]


## Non-Functional Requirements

- システム中核は Python で実装する。
- モデル配布とルーティングは ollama-control-plane を利用する。
- UI は日本語を標準とする。
- 重要操作は監査ログに残す。
- ジョブにはタイムアウト、再試行、キャンセル機能を持たせる。
- secrets は最小権限で管理し、モデル実行へ直接露出しない。[^5_8]


## MVP Screens

- ダッシュボード
- 課題キュー一覧
- 課題実行詳細
- PR / レビュー一覧
- 承認センター
- 連携・ポリシー設定
- 監査ログ / 実行履歴


## Acceptance Criteria

- 課題 1 件を Backlog または Redmine から取り込み、AI が draft PR まで生成できること。[^5_2][^5_1][^5_3]
- PR と元課題が相互リンクされること。[^5_9][^5_3]
- レビュー指摘を取り込み、少なくとも 1 回は再修正できること。[^5_5]
- main への merge は人間承認なしでは行われないこと。
- 監査ログから主要イベントを追跡できること。e 経由で差し替えできる。[^5_8]

<div align="center">⁂</div>

[^5_1]: https://backlog.com/ja/

[^5_2]: https://www.redmine.org

[^5_3]: https://github.com/All-Hands-AI/OpenHands/blob/main/openhands/resolver/README.md

[^5_4]: https://backlog.com/ja/function/

[^5_5]: https://docs.devin.ai/work-with-devin/devin-review

[^5_6]: https://github.blog/changelog/2026-03-26-ask-copilot-to-resolve-merge-conflicts-on-pull-requests/

[^5_7]: https://support-ja.backlog.com/hc/ja/articles/360035643434-ユーザーの権限

[^5_8]: https://docs.devin.ai/integrations/overview

[^5_9]: https://linear.app/integrations/github

[^5_10]: https://ollama.com/library/gemma3:12b

[^5_11]: https://ollama.com/library/qwen2.5-coder:14b

[^5_12]: https://ollama.com/danielsheep/Qwen3-Coder-30B-A3B-Instruct-1M-Unsloth

[^5_13]: https://github.blog/changelog/2026-04-13-fix-merge-conflicts-in-three-clicks-with-copilot-cloud-agent/


---

# このシステム名を考えて

日本企業の現場運用に馴染み、かつアジャイル開発のバックログからマージまでを橋渡しするというコンセプトを表現するシステム名をいくつか提案します。

### 日本語・文化的なニュアンスを込める場合

- **Kakehashi (かけはし)**: バックログとコードリポジトリ、そして人間とAIを繋ぐ架け橋という役割を直感的に伝えます。
- **Kado-Kake (かどかけ)**: 「課題（Kado）から書きかけ（Kake）」のコードへ、というダブルミーニングです。
- **Gembot (げんぼっと)**: 日本的な「現場（Gemba）」で動く Bot というニュアンスで、現場の運用フローを重視する姿勢を表します。


### 機能・価値をストレートに表現する場合

- **BacklogFlow (バックログフロー)**: バックログからマージフローまでを自動化することに焦点を当てた、最も機能が伝わりやすい名前です。
- **IssueBridge (イシューブリッジ)**: 課題（Issue）から解決までの隔たりをAIで繋ぐ（Bridge）というシンプルで力強い名前です。
- **MergeSprint (マージスプリント)**: アジャイルの「スプリント」を高速で「マージ」まで回すという、開発速度向上を想起させる名前です。


### 信頼性・安全性を強調する場合

- **AegisFlow (イージスフロー)**: 承認フローや監査といった「守り（ガードレール）」を大切にしつつ、フローを自動化するという意味合いです。
- **GuardTask (ガードタスク)**: 安全（Guard）にタスクを処理する、日本企業向けの堅実さを強調した名前です。

***

**選定のアドバイス:**
あなたが目指す「日本企業の実務フローに安全に乗る」というコンセプトからすると、**「Kakehashi」** はプロジェクトの立ち位置として非常に分かりやすく、愛着も湧きやすいはずです。一方で、社内ツールやプロダクト名として機能性を重視するなら **「BacklogFlow」** が最も誤解がありません。

この名前で GitHub リポジトリを作成し、先ほど生成したドキュメント類を格納すれば、開発の方向性が非常にクリアになります。どれかピンとくるものはありますか？

---

# Kakehashi を採用したい

`Kakehashi`、素晴らしい選択です。日本企業の現場運用に寄り添い、人とAI、課題とコードを繋ぐというコンセプトが非常に洗練されています。

この名前で開発を進めるために、次に役立つ**「GitHub リポジトリの推奨構造」**と、Claude Code に投げる**「最初の実装指示文」**を作成しました。

### リポジトリ構成案 (`Kakehashi`)

この構成で `mkdir` を進めると、後から機能追加や接続先（Connector）の増強がスムーズです。

```text
Kakehashi/
├── README.md             # プロジェクト概要、利用目的
├── CLAUDE.md             # 先ほど作成したファイル
├── docs/                 # ドキュメント (INDEX, requirements, architecture)
├── apps/
│   ├── api/              # FastAPI バックエンド
│   ├── supervisor/       # オーケストレーター (ロジックの要)
│   └── worker/           # 実装ワーカー (Git, テスト, リント)
├── packages/
│   ├── connectors/       # Backlog, Redmine, GitHub, GitLab 連携
│   ├── policies/         # 実行可否、危険度、承認ロジック
│   └── models/           # ollama-control-plane 接続
└── tests/                # ユニットテスト、インテグレーションテスト
```


### Claude Code への最初の一歩 (実装指示文)

Claude Code を立ち上げ、以下のプロンプトをそのまま投げてください。これにより、`CLAUDE.md` や `docs/` を参照しながら、まずは最小構成（MVP）の設計図から作り始めてくれます。

```markdown
Kakehashi プロジェクトを開始します。
提供済みの docs/ フォルダ内のドキュメント（architecture.md, product-requirements.md）を読み込み、以下のタスクを完了してください。

1. `apps/supervisor` と `apps/api` の初期スケルトンを作成すること。
2. まず、`Backlog` から課題を取得し、その内容を表示するだけの最小限の CLI コマンド (例: `kakehashi fetch <issue_id>`) を実装すること。
3. `pydantic` を使って、共通ドメインモデル `IssueTask` を定義すること。
4. すべてのログは `logs/` フォルダへ出力する構成にすること。

アーキテクチャの責務分離（Supervisor が制御、Connector が通信）を厳守してください。
```

この指示で進めれば、まずは「Backlog から課題が引ける」という MVP の一番大切な要素が固まります。もし、この後のディレクトリ作成やファイル生成を私が直接行っておく必要がある場合はおっしゃってください。

