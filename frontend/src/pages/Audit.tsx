import { useQuery } from "@tanstack/react-query";
import api from "../api/client";
import type { AuditEvent } from "../types";

const fetchAudit = () => api.get<AuditEvent[]>("/audit/").then((r) => r.data);

export function Audit() {
  const { data, isLoading } = useQuery({ queryKey: ["audit"], queryFn: fetchAudit });

  return (
    <div>
      <h1 style={{ marginBottom: 24, fontSize: 24, fontWeight: 700 }}>監査ログ</h1>
      <div style={{ background: "#fff", borderRadius: 8, boxShadow: "0 1px 4px rgba(0,0,0,.08)", overflow: "hidden" }}>
        <table style={{ width: "100%", borderCollapse: "collapse", fontSize: 13 }}>
          <thead>
            <tr style={{ background: "#f8f9fa" }}>
              {["日時", "アクター", "イベント", "対象タイプ", "対象ID"].map((h) => (
                <th key={h} style={{ padding: "12px 16px", textAlign: "left", fontWeight: 600, color: "#555", borderBottom: "1px solid #eee" }}>{h}</th>
              ))}
            </tr>
          </thead>
          <tbody>
            {isLoading && <tr><td colSpan={5} style={{ padding: 24, textAlign: "center", color: "#999" }}>読み込み中...</td></tr>}
            {data?.map((e) => (
              <tr key={e.id} style={{ borderBottom: "1px solid #f0f0f0" }}>
                <td style={{ padding: "10px 16px", color: "#999", whiteSpace: "nowrap" }}>
                  {new Date(e.occurred_at).toLocaleString("ja-JP")}
                </td>
                <td style={{ padding: "10px 16px" }}>
                  <span style={{ fontSize: 11, background: "#eee", borderRadius: 4, padding: "2px 6px", marginRight: 4 }}>{e.actor_type}</span>
                  {e.actor_id}
                </td>
                <td style={{ padding: "10px 16px", fontFamily: "monospace", color: "#6c8ef5" }}>{e.event_type}</td>
                <td style={{ padding: "10px 16px", color: "#666" }}>{e.target_type}</td>
                <td style={{ padding: "10px 16px", fontFamily: "monospace", fontSize: 11, color: "#999" }}>{e.target_id.slice(0, 8)}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
