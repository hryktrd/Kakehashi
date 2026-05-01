# Product Requirements

## Overview

本プロダクトは、Backlog または Redmine で管理される課題を起点として、AI エージェントが課題理解、実装、テスト、Pull Request 作成、レビュー対応補助までを行う日本企業向け B2B 開発支援システムである。[cite:38][cite:48][cite:54]

Backlog は課題、担当、進捗可視化、権限制御を備えたプロジェクト管理基盤であり、Redmine は tracker、status、workflow、custom field を柔軟に構成できるため、本プロダクトはその既存運用を壊さずに GitHub / GitLab と接続することを重視する。[cite:39][cite:42][cite:48][cite:51]

## Objectives

- PO が作成した課題を AI が実装可能な指示に変換する。
- AI が branch 作成、実装、テスト、draft PR 作成まで実行する。[cite:54]
- 人間レビューと承認を前提に、安全な backlog-to-merge ワークフローを実現する。[cite:17][cite:55]
- 日本企業向けに、監査、権限、承認、停止制御を強化する。[cite:19][cite:65]

## Non-Objectives

- 初期 MVP では本番自動デプロイは対象外。
- 初期 MVP では自律的な本番マージを対象外とする。
- 初期 MVP では複数課題横断の大規模リファクタリングは対象外。
- 初期 MVP では AI に PM 判断や優先順位変更を委譲しない。

## Users

### Administrator
- 連携先設定を行う。
- 承認ポリシーを設定する。
- 監査ログと失敗履歴を確認する。[cite:19]

### PO / PM
- Backlog / Redmine で課題を作成する。[cite:38][cite:48]
- AI 実行を開始する。
- AI からの質問に回答する。

### Developer / Reviewer
- PR をレビューする。[cite:17]
- 差し戻しや承認を行う。
- 必要に応じて手動修正へ切り替える。

## Core Use Cases

1. PO が Backlog または Redmine に課題を登録する。[cite:38][cite:48]
2. システムが課題を取得し、属性、本文、コメントを解析する。
3. AI が不足要件、曖昧点、危険度を抽出する。
4. 要件不足なら PO に質問し、回答後に再評価する。
5. 実行可能と判定された課題について branch を作成し、実装、テスト、lint を行う。
6. draft PR を作成し、課題と相互リンクする。[cite:16][cite:54]
7. レビューコメントを取り込み、AI が再修正を行う。[cite:17][cite:55]
8. 人間が承認し、必要に応じて merge を行う。

## Functional Requirements

### 1. Issue Ingestion
- Backlog から課題一覧、課題詳細、コメント、担当者、優先度、状態を取得できること。[cite:38][cite:42]
- Redmine から issue、tracker、status、custom field を取得できること。[cite:48][cite:51]
- 課題ソースを統一ドメインモデルに正規化できること。

### 2. Requirement Analysis
- 課題本文から目的、作業対象、受け入れ条件候補を抽出できること。
- 不足要件、曖昧点、リスクを抽出できること。
- AI 実行可否を判定できること。

### 3. Execution
- Git branch または worktree を作成できること。
- ローカルまたは隔離環境で実装、テスト、lint を実行できること。
- 実行ログ、生成差分、失敗理由を保存できること。

### 4. Pull Request Automation
- GitHub または GitLab に draft PR を作成できること。[cite:19][cite:54]
- PR に課題ID、要約、変更点、テスト結果を記載できること。
- 元課題に PR URL と状態を反映できること。[cite:16]

### 5. Review Handling
- PR コメントやレビュー指摘を取得できること。[cite:17]
- AI が指摘内容を解釈し、再修正を実行できること。
- merge conflict を検知し、解消案または再実行要求を出せること。[cite:55][cite:61]

### 6. Approval and Safety
- 高リスク変更を自動判定し、人間承認を要求できること。
- 認証、決済、インフラ、DB migration を要承認カテゴリとして扱えること。
- CI 失敗時に自動停止できること。
- 実行停止、再実行、手動引き継ぎができること。

### 7. Auditability
- 誰が、いつ、どの課題に対して何を実行したか記録できること。
- 生成した branch、commit、PR、レビュー応答を追跡できること。
- 承認履歴と失敗理由を保管できること。[cite:19]

## Non-Functional Requirements

- システム中核は Python で実装する。[cite:31]
- モデル配布とルーティングは ollama-control-plane を利用する。[cite:33]
- UI は日本語を標準とする。
- 重要操作は監査ログに残す。
- ジョブにはタイムアウト、再試行、キャンセル機能を持たせる。
- secrets は最小権限で管理し、モデル実行へ直接露出しない。[cite:19]

## MVP Screens

- ダッシュボード
- 課題キュー一覧
- 課題実行詳細
- PR / レビュー一覧
- 承認センター
- 連携・ポリシー設定
- 監査ログ / 実行履歴

## Acceptance Criteria

- 課題 1 件を Backlog または Redmine から取り込み、AI が draft PR まで生成できること。[cite:38][cite:48][cite:54]
- PR と元課題が相互リンクされること。[cite:16][cite:54]
- レビュー指摘を取り込み、少なくとも 1 回は再修正できること。[cite:17]
- main への merge は人間承認なしでは行われないこと。
- 監査ログから主要イベントを追跡できること。[cite:19]
