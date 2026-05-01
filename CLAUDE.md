# CLAUDE.md

## Project
Backlog / Redmine を起点に、AI エージェントが課題解釈、実装、テスト、Pull Request 作成、レビュー対応補助までを行う日本企業向け backlog-to-merge orchestration プロダクト。[cite:38][cite:48][cite:54]

## Goal
- PO が課題を作成するだけで、AI が実装可能な単位まで具体化する。[cite:38][cite:42]
- AI が branch 作成、実装、テスト、draft PR 作成まで実行する。[cite:54]
- 人間承認を前提に、安全にレビューとマージ手前までを自動化する。[cite:17][cite:55]

## Non-Goals
- 初期 MVP では本番自動デプロイは行わない。
- 初期 MVP では main ブランチへの完全自動 merge を必須にしない。
- 初期 MVP では複数課題をまたぐ大規模設計変更は扱わない。

## Primary Users
- 管理者: 連携設定、ポリシー設定、監査確認。[cite:63][cite:48]
- PO / PM: 課題作成、AI 実行開始、要件質問への回答。[cite:38]
- 開発者 / Reviewer: PR 確認、差し戻し、承認。[cite:17]

## MVP Scope
1. Backlog または Redmine から課題を取得する。[cite:38][cite:48]
2. 課題本文、コメント、属性から AI 実装指示を生成する。
3. 不足要件や曖昧点を抽出し、PO に返す。
4. GitHub または GitLab に branch を作成し、実装、テスト、lint を実行する。[cite:19][cite:54]
5. draft PR を作成し、元課題と相互リンクする。[cite:16][cite:54]
6. レビューコメントを取り込み、再修正を行う。[cite:17][cite:55]
7. すべての実行と承認を監査ログに残す。[cite:19]

## System Shape
- Python 製 Supervisor が全体制御を担う。
- ollama-control-plane をモデル実行基盤として利用し、モデルの配布、選択、制限を一元管理する。[cite:31][cite:33]
- Connectors は Backlog、Redmine、GitHub、GitLab、Slack を対象とする。[cite:19][cite:38][cite:48]

## Recommended Local Models
- Planner / Classifier: gemma3:12b。[cite:99]
- Default Coder: qwen2.5-coder:14b。[cite:95]
- Hard-task Fallback: Qwen3-Coder-30B の 16GB 向け軽量 quant。[cite:91]

## Constraints
- 日本語 UI を前提とする。
- 重要操作はすべて監査可能であること。[cite:19]
- 高リスク変更は人間承認必須とする。
- secrets は最小権限で管理する。[cite:19]

## Deliverables Expected From Claude Code
- docs/architecture.md に基づく実装計画。
- API、Worker、Connector、UI の最小構成。
- 監査ログとジョブ状態を持つ永続化設計。
- MVP デモで「課題 1 件から draft PR 作成」まで確認できること。[cite:54]
