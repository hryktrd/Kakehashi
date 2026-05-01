# Architecture

## Overview

本システムは、課題管理、AI 推論、コード実行、Pull Request 作成、承認制御を分離した構成を取る。Backlog / Redmine と GitHub / GitLab の間に Python 製 Supervisor を置き、モデル実行は ollama-control-plane に委譲する。[cite:38][cite:48][cite:19][cite:31][cite:33]

## Top-Level Components

| Component | Responsibility |
|---|---|
| Web API / UI | 画面表示、認証、設定、ジョブ操作 |
| Supervisor | 課題解析、ポリシー判定、モデル選択、ジョブ制御 |
| Worker | Git 操作、実装、テスト、lint、PR 作成 |
| Connectors | Backlog、Redmine、GitHub、GitLab、Slack 連携 |
| Model Gateway | ollama-control-plane 経由の推論実行 |
| Database | ジョブ、課題、PR、承認、監査ログ保存 |

## Logical Flow

1. Connector が Backlog / Redmine の課題を取得する。[cite:38][cite:48]
2. Supervisor が課題を正規化し、要件抽出と危険度判定を行う。
3. 不足要件がある場合は質問を生成し、課題側または UI へ返す。
4. 実行可能なら Worker にジョブを割り当てる。
5. Worker が branch 作成、実装、テスト、lint を実行する。
6. Connector が GitHub / GitLab に draft PR を作成する。[cite:19][cite:54]
7. レビューコメント発生時は再度 Supervisor が修正ジョブを起動する。[cite:17][cite:55]
8. 承認後のみ merge を許可する。

## Domain Model

### IssueTask
- source_type: backlog | redmine
- source_project_id
- source_issue_id
- title
- description
- comments
- tracker_or_issue_type
- status
- assignee
- priority
- custom_fields

### ExecutionJob
- job_id
- issue_ref
- state
- risk_level
- plan_summary
- selected_model
- branch_name
- started_at
- finished_at
- failure_reason

### PullRequestRecord
- repo
- pr_number
- pr_url
- state
- review_state
- ci_state
- merge_conflict

### AuditEvent
- actor_type: human | agent | system
- actor_id
- event_type
- target_type
- target_id
- payload
- occurred_at

## Policy Layer

Policy Layer は、課題ごとの実行可否と承認条件を判定する。

### Required Policies
- tracker / issue type 単位での実行可否。[cite:48][cite:51]
- 高リスク変更の承認要求。
- 認証、決済、インフラ、DB migration の保護。
- CI 失敗時停止。
- merge は人間承認後のみ許可。

## Model Routing

RTX 16GB クラスでは、日常運用は 14B 前後が現実的であり、Qwen3-Coder 30B 系は軽量 quant と短め context での補助利用が向く。[cite:95][cite:91]

### Default Routing
- Planner / Classifier: `gemma3:12b`。[cite:99]
- Default Coder: `qwen2.5-coder:14b`。[cite:95]
- Hard Task Fallback: `Qwen3-Coder-30B` 16GB 向け quant。[cite:91]

### Routing Rules
- 要約、分類、曖昧点抽出は軽量モデルを優先する。
- 単一または少数ファイルの実装修正は 14B coder を使う。
- 多ファイル変更や難しいレビュー修正は 30B fallback を使う。
- 長大コンテキストを常用せず、必要部分だけを取り込む。

## Suggested Tech Stack

- Backend API: FastAPI
- Frontend: React または Next.js
- Worker: Python subprocess / container execution
- DB: PostgreSQL
- Queue: Redis または Postgres ベースジョブキュー
- VCS Integration: GitHub App または token、GitLab token
- Model Gateway: ollama-control-plane

## Security

- Connector は最小権限 token を使用する。[cite:19]
- secrets は DB 平文保存を避け、外部 secret store または暗号化保存を行う。
- 実行環境は課題ごとに分離する。
- 監査ログは改ざん検知しやすい形式で保存する。

## MVP Delivery Plan

### Phase 1
- Backlog 連携
- GitHub 連携
- qwen2.5-coder:14b による実装
- draft PR 作成
- UI の最小 3 画面、課題一覧、課題詳細、PR 一覧

### Phase 2
- Redmine 連携
- レビュー再修正
- 承認センター
- 監査ログ画面
- gemma3 分類と 30B fallback 追加

## Definition of Done

- 課題取り込みから draft PR 作成までが一連で動作する。[cite:54]
- 失敗時に原因が UI と監査ログで追跡できる。[cite:19]
- モデルは ollama-control-plane 経由で差し替えできる。[cite:33]
- 人間承認なしでは main に merge されない。
