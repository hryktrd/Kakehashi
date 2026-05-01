# Docs Index

このディレクトリは、Backlog / Redmine 起点の AI 開発エージェントの要件、設計、実装境界をまとめる。[cite:38][cite:48]

## Documents

- `product-requirements.md`: プロダクト要件、対象ユーザー、MVP 範囲、受け入れ基準。
- `architecture.md`: システム構成、責務分離、主要コンポーネント、モデル戦略。

## Reading Order

1. `../CLAUDE.md` を読み、プロジェクトの目的と制約を理解する。
2. `product-requirements.md` を読み、何を作るかを確定する。
3. `architecture.md` を読み、どう作るかを決める。

## Implementation Rules

- 初期 MVP では Backlog または Redmine のどちらか片方から始めてもよいが、設計は両対応を見据える。[cite:38][cite:48]
- 初期 MVP では GitHub 優先でよいが、GitLab を将来追加しやすい責務分離を行う。[cite:19]
- main / release への自動 merge は初期段階では無効化し、人間承認を必須にする。[cite:17][cite:55]
- 監査ログ、承認履歴、失敗理由は最初から保存対象とする。[cite:19]

## Suggested Repository Areas

- `apps/api`: API と UI バックエンド
- `apps/worker`: ジョブ実行ワーカー
- `apps/supervisor`: オーケストレーター
- `packages/connectors`: Backlog / Redmine / GitHub / GitLab 連携
- `packages/policies`: 実行可否、危険度、承認条件判定
- `packages/models`: ollama-control-plane 接続とモデルルーティング
- `packages/domain`: 課題、PR、ジョブ、監査ログなどのドメインモデル

## Success Condition

最小成功条件は、1 件の課題を取り込み、AI が実装し、テストし、draft PR を作成し、課題に結果を返せることとする。[cite:54][cite:16]
