export function Settings() {
  return (
    <div>
      <h1 style={{ marginBottom: 24, fontSize: 24, fontWeight: 700 }}>設定</h1>
      <div style={{ background: "#fff", borderRadius: 8, padding: 24, boxShadow: "0 1px 4px rgba(0,0,0,.08)" }}>
        <p style={{ color: "#666" }}>連携設定・ポリシールールは API 経由で管理できます。</p>
        <ul style={{ marginTop: 16, fontSize: 14, color: "#555", lineHeight: 2 }}>
          <li><code>GET  /api/v1/settings/connectors</code> — 連携設定一覧</li>
          <li><code>POST /api/v1/settings/connectors</code> — 連携設定追加</li>
          <li><code>GET  /api/v1/settings/policies</code> — ポリシールール一覧</li>
          <li><code>POST /api/v1/settings/policies</code> — ポリシールール追加</li>
        </ul>
      </div>
    </div>
  );
}
