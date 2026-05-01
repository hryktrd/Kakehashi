# Kakehashi（架け橋）

> Backlog / Redmine の課題を起点に、AI が branch 作成・実装・テスト・Draft PR 作成まで一気通貫で実行する、日本企業向け backlog-to-merge 自動化プラットフォーム。

---

## 概要

日本のソフトウェア開発現場では、課題管理（Backlog / Redmine）とコードレビュー（GitHub / GitLab）の間に大きな手作業の断絶があります。PO が書いた課題をエンジニアが読み解き、ブランチを切り、実装し、PR を作成するまでのサイクルが属人的・反復的なコストを生んでいます。

**Kakehashi** はその断絶を AI エージェントで埋めます。PO が課題を登録するだけで、AI が要件を解釈し、コードを生成し、Draft PR を自動作成します。人間のレビューと承認を前提とした安全設計で、「AI が暴走して本番を壊す」リスクを排除しながら、開発サイクルを大幅に短縮します。

---

## 日本企業文化への特化

日本企業の開発プロセスには、海外製 AI コーディングツールがそのままでは対応しにくい固有の特性があります。Kakehashi はこれらを設計の中心に置いています。

### 承認フロー・稟議文化への対応

日本のチームでは、変更をマージする前に上長や特定の承認者の確認を得ることが一般的です。Kakehashi は「人間承認なしに main へマージしない」を原則とし、承認センター画面から担当者が明示的に承認するまで処理を止めます。承認の事実は監査ログに記録され、後から「誰が・いつ・何を承認したか」を追跡できます。

### Backlog / Redmine との既存運用の共存

国内シェアの高い Backlog と、SI・官公庁で広く使われる Redmine の両方をファーストクラスでサポートします。既存のトラッカー設定・カスタムフィールド・ワークフローを壊さず、そのまま AI 実行のトリガーとして活用できます。

### 高リスク変更の自動保護

認証・決済・インフラ・DB マイグレーションなど、障害が大きなインパクトを持つ変更を自動的に検出し、必ず人間の承認を要求します。ポリシーはトラッカー単位・キーワード単位で管理者が設定でき、現場のリスク判断基準を反映できます。

### 全操作の監査証跡

「誰が・いつ・どの課題に対して・何をしたか」をすべて監査ログに記録します。AI の行動も人間の承認も同一ログで追跡でき、インシデント発生時の原因追跡や、コンプライアンス対応に使えます。

### 日本語 UI 標準

画面・メッセージ・エラー表示はすべて日本語を標準とします。

---

## アーキテクチャ

```
Backlog / Redmine
       │ 課題取得
       ▼
┌─────────────────────────────────────────────────────┐
│                    Kakehashi                         │
│                                                      │
│  Connector  →  Supervisor  →  Worker                 │
│  (課題取得)    (解析・判定)    (実装・PR作成)          │
│       │              │              │                │
│       └──────────────┴──────────────┘                │
│                      │                              │
│              PostgreSQL (ジョブ・監査ログ)            │
│              Redis    (Celery キュー)                │
│              FastAPI  (Web API)                      │
│              React    (管理 UI)                      │
└──────────────────────┬──────────────────────────────┘
                       │ モデル推論
                       ▼
             ollama-control-plane
             (qwen2.5-coder:14b 等)
                       │ branch / PR
                       ▼
              GitHub / GitLab
```

### コンポーネント詳細

| コンポーネント | 役割 |
|---|---|
| **Connector** | Backlog・Redmine・GitHub・GitLab・Slack との API 通信 |
| **Supervisor** | 課題正規化、ポリシー判定（リスク評価）、モデル選択、ジョブ制御 |
| **Worker** | branch 作成、LLM によるコード生成、commit、Draft PR 作成、レビュー修正 |
| **Model Gateway** | ollama-control-plane の OpenAI 互換エンドポイント経由で推論を実行 |
| **Web API** | FastAPI による REST API（課題・ジョブ・PR・監査ログ・設定） |
| **UI** | React + TanStack Query によるダッシュボード・承認センター |
| **DB** | PostgreSQL（IssueTask / ExecutionJob / PullRequestRecord / AuditEvent） |
| **Queue** | Redis + Celery による非同期ジョブ実行 |

### 実行フロー

```
1. PO が Backlog / Redmine に課題を登録
2. Kakehashi が課題を取得 → 統一ドメインモデルに正規化
3. AI が要件・曖昧点・リスクを抽出（qwen2.5-coder:14b）
4. ポリシーエンジンが実行可否・承認要否を判定
   ├─ 高リスク → 承認待ちで停止、管理者に通知
   └─ 低リスク → 自動で実行キューへ
5. Worker が branch 作成 → コード生成 → commit
6. GitHub / GitLab に Draft PR を作成、課題へ URL を反映
7. レビューコメントを取り込み AI が再修正
8. 承認センターで人間が承認 → merge（手動）
```

### モデル構成（現在）

| ロール | モデル |
|---|---|
| Planner / Coder / Fallback | `qwen2.5-coder:14b`（ollama-control-plane 経由） |

ollama-control-plane にモデルを追加すれば、`config.py` の `model_planner` / `model_coder` / `model_fallback` を変更するだけで切り替えられます。

### セキュリティ設計

- Connector は最小権限トークンのみ使用
- secrets は Fernet 暗号化して DB に保存（平文保存なし）
- 認証・決済・インフラ・DB マイグレーション系の変更は自動で要承認に昇格
- main ブランチへの自動マージは実装しない（人間承認必須）
- 全操作を監査ログに記録（actor_type: human / agent / system）

---

## 使い方

### 前提条件

- Python 3.11+
- Docker / Docker Compose
- ollama-control-plane（モデル推論基盤）
- Backlog または Redmine のアカウント・API キー
- GitHub または GitLab のトークン

### 1. リポジトリ準備

```bash
git clone <this-repo>
cd Kakehashi
cp .env.example .env
```

`.env` を編集して各種 API キーを設定します。

```env
# ollama-control-plane
MODEL_GATEWAY_URL=https://your-ocp-host
MODEL_GATEWAY_API_KEY=sk-proj-xxx

# GitHub
GITHUB_TOKEN=ghp_xxx

# Backlog
BACKLOG_SPACE=your-space
BACKLOG_API_KEY=xxx

# Redmine（利用する場合）
REDMINE_URL=https://your-redmine.example.com
REDMINE_API_KEY=xxx

SECRET_KEY=your-random-secret
```

### 2. Docker で起動

```bash
docker compose up -d
```

| サービス | URL |
|---|---|
| Web UI | http://localhost:3000 |
| API / Swagger | http://localhost:8000/docs |

### 3. ローカル開発（Docker なし）

```bash
# バックエンド
cd backend
uv venv .venv
uv pip install -e ".[dev]"
alembic upgrade head
uvicorn app.main:app --reload

# フロントエンド（別ターミナル）
cd frontend
npm install
npm run dev
```

### 4. テスト実行

```bash
cd backend

# 単体テスト（LLM 不要）
.venv/Scripts/python -m pytest ../tests/unit/ -v

# API 結合テスト（DB 不要・SQLite in-memory）
.venv/Scripts/python -m pytest ../tests/integration/test_api.py -v

# OCP 結合テスト（ollama-control-plane が必要）
OCP_API_KEY=sk-proj-xxx .venv/Scripts/python -m pytest ../tests/integration/test_model_gateway.py -v -s
```

### 5. 課題を取り込む（API）

```bash
curl -X POST http://localhost:8000/api/v1/issues/ingest \
  -H "Content-Type: application/json" \
  -d '{
    "source_type": "backlog",
    "project_id": "YOUR_PROJECT_ID",
    "issue_id": "123",
    "repo": "owner/repo",
    "vcs": "github"
  }'
```

レスポンスに含まれる `job_id` でジョブの状態を追跡できます。

```bash
curl http://localhost:8000/api/v1/jobs/{job_id}
```

### 6. ジョブを承認して実行

リスク判定で承認待ち（`waiting_clarification`）になったジョブは、UI の承認センターまたは API で承認します。

```bash
# 承認
curl -X POST http://localhost:8000/api/v1/jobs/{job_id}/approve \
  -H "Content-Type: application/json" \
  -d '{"approver_id": "your-name"}'

# 実行開始
curl -X POST http://localhost:8000/api/v1/jobs/{job_id}/start \
  -H "Content-Type: application/json" \
  -d '{"repo": "owner/repo", "vcs": "github"}'
```

---

## ディレクトリ構成

```
Kakehashi/
├── backend/
│   ├── app/
│   │   ├── api/          # FastAPI ルート（/issues /jobs /prs /audit /settings）
│   │   ├── connectors/   # Backlog, Redmine, GitHub, GitLab クライアント
│   │   ├── supervisor/   # Orchestrator, PolicyEngine, ModelRouter, IssueAnalyzer
│   │   ├── worker/       # JobExecutor, CodeGenerator, ReviewFixer, Celery tasks
│   │   ├── models/       # SQLAlchemy モデル（5 テーブル）
│   │   ├── schemas/      # Pydantic スキーマ
│   │   └── core/         # config, database, audit, security
│   ├── migrations/       # Alembic マイグレーション
│   └── pyproject.toml
├── frontend/
│   └── src/
│       ├── pages/        # Dashboard, Issues, IssueDetail, PullRequests, Audit, Settings
│       ├── components/   # Layout, Badge
│       └── api/          # axios クライアント
├── tests/
│   ├── unit/             # PolicyEngine, ModelRouter, Normalizer
│   └── integration/      # FastAPI + OCP 結合テスト
├── docs/
│   ├── architecture.md
│   └── product-requirements.md
├── docker-compose.yml
└── .env.example
```

---

## MVP 画面一覧

| 画面 | 説明 |
|---|---|
| ダッシュボード | ジョブ数・承認待ち数・オープン PR 数のサマリー |
| 課題キュー | 課題取り込みフォーム・一覧（リスク・状態付き） |
| 課題詳細 | AI 分析結果・確認事項・ジョブ操作（承認・実行・キャンセル） |
| PR / レビュー一覧 | PR の状態・CI・承認ステータス管理 |
| 監査ログ | 全イベントの時系列ログ（アクター・イベント種別・対象） |
| 設定 | Connector 設定・ポリシールール管理 |

---

## ロードマップ

### Phase 1（現在 / MVP）
- [x] Backlog 連携
- [x] GitHub 連携
- [x] `qwen2.5-coder:14b` による実装・Draft PR 自動作成
- [x] ポリシーエンジン（リスク判定・承認制御）
- [x] 監査ログ
- [x] React 管理 UI（6 画面）

### Phase 2
- [ ] Redmine 連携
- [ ] レビュー再修正フロー（AI による指摘対応コミット）
- [ ] 承認センター画面の強化
- [ ] `gemma3:12b` Planner + 30B Fallback モデル追加
- [ ] Slack 通知連携

### Phase 3
- [ ] webhook による課題自動取り込み
- [ ] CI 結果の自動監視・再実行
- [ ] マルチリポジトリ対応
- [ ] 監査ログのエクスポート（CSV / JSON）

---

## ライセンス

Private / Internal use only.
