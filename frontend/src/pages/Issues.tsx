import { useState } from "react";
import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import { Link } from "react-router-dom";
import { fetchIssues, ingestIssue } from "../api/issues";
import { Badge } from "../components/Badge";

export function Issues() {
  const qc = useQueryClient();
  const { data, isLoading } = useQuery({ queryKey: ["issues"], queryFn: fetchIssues });
  const [form, setForm] = useState({ source_type: "backlog", project_id: "", issue_id: "", repo: "", vcs: "github" });
  const [msg, setMsg] = useState("");

  const ingest = useMutation({
    mutationFn: ingestIssue,
    onSuccess: (res) => {
      setMsg(`ジョブ作成: ${res.job_id} (${res.state})`);
      qc.invalidateQueries({ queryKey: ["issues"] });
      qc.invalidateQueries({ queryKey: ["jobs"] });
    },
    onError: (e: Error) => setMsg(`エラー: ${e.message}`),
  });

  return (
    <div>
      <h1 style={{ marginBottom: 24, fontSize: 24, fontWeight: 700 }}>課題キュー</h1>

      <div style={{ background: "#fff", borderRadius: 8, padding: 24, marginBottom: 24, boxShadow: "0 1px 4px rgba(0,0,0,.08)" }}>
        <h2 style={{ fontSize: 16, marginBottom: 16 }}>課題を取り込む</h2>
        <div style={{ display: "flex", gap: 8, flexWrap: "wrap" }}>
          <select value={form.source_type} onChange={(e) => setForm({ ...form, source_type: e.target.value })}
            style={{ padding: "6px 12px", border: "1px solid #ddd", borderRadius: 4 }}>
            <option value="backlog">Backlog</option>
            <option value="redmine">Redmine</option>
          </select>
          {(["project_id", "issue_id", "repo"] as const).map((k) => (
            <input key={k} placeholder={k} value={form[k]} onChange={(e) => setForm({ ...form, [k]: e.target.value })}
              style={{ padding: "6px 12px", border: "1px solid #ddd", borderRadius: 4, flex: 1, minWidth: 120 }} />
          ))}
          <select value={form.vcs} onChange={(e) => setForm({ ...form, vcs: e.target.value })}
            style={{ padding: "6px 12px", border: "1px solid #ddd", borderRadius: 4 }}>
            <option value="github">GitHub</option>
            <option value="gitlab">GitLab</option>
          </select>
          <button onClick={() => ingest.mutate(form)} disabled={ingest.isPending}
            style={{ padding: "6px 20px", background: "#6c8ef5", color: "#fff", border: "none", borderRadius: 4, cursor: "pointer" }}>
            {ingest.isPending ? "処理中..." : "取り込む"}
          </button>
        </div>
        {msg && <div style={{ marginTop: 8, fontSize: 13, color: "#555" }}>{msg}</div>}
      </div>

      <div style={{ background: "#fff", borderRadius: 8, boxShadow: "0 1px 4px rgba(0,0,0,.08)", overflow: "hidden" }}>
        <table style={{ width: "100%", borderCollapse: "collapse", fontSize: 14 }}>
          <thead>
            <tr style={{ background: "#f8f9fa" }}>
              {["ソース", "課題ID", "タイトル", "リスク", "ステータス", "作成日"].map((h) => (
                <th key={h} style={{ padding: "12px 16px", textAlign: "left", fontWeight: 600, color: "#555", borderBottom: "1px solid #eee" }}>{h}</th>
              ))}
            </tr>
          </thead>
          <tbody>
            {isLoading && <tr><td colSpan={6} style={{ padding: 24, textAlign: "center", color: "#999" }}>読み込み中...</td></tr>}
            {data?.map((issue) => (
              <tr key={issue.id} style={{ borderBottom: "1px solid #f0f0f0" }}>
                <td style={{ padding: "12px 16px" }}><Badge label={issue.source_type} /></td>
                <td style={{ padding: "12px 16px", fontFamily: "monospace", color: "#666" }}>{issue.source_issue_id}</td>
                <td style={{ padding: "12px 16px" }}>
                  <Link to={`/issues/${issue.id}`} style={{ color: "#6c8ef5" }}>{issue.title}</Link>
                </td>
                <td style={{ padding: "12px 16px" }}><Badge label={issue.risk_level} /></td>
                <td style={{ padding: "12px 16px" }}><Badge label={issue.status} /></td>
                <td style={{ padding: "12px 16px", color: "#999" }}>{new Date(issue.created_at).toLocaleDateString("ja-JP")}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
