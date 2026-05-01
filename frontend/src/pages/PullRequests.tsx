import { useState } from "react";
import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import { fetchPRs, approvePR } from "../api/prs";
import { Badge } from "../components/Badge";

export function PullRequests() {
  const qc = useQueryClient();
  const { data, isLoading } = useQuery({ queryKey: ["prs"], queryFn: fetchPRs });
  const [approverId, setApproverId] = useState("admin");

  const approve = useMutation({
    mutationFn: (prId: string) => approvePR(prId, approverId),
    onSuccess: () => qc.invalidateQueries({ queryKey: ["prs"] }),
  });

  return (
    <div>
      <h1 style={{ marginBottom: 24, fontSize: 24, fontWeight: 700 }}>PR / レビュー一覧</h1>
      <div style={{ marginBottom: 16, display: "flex", gap: 8, alignItems: "center" }}>
        <label style={{ fontSize: 14 }}>承認者 ID:</label>
        <input value={approverId} onChange={(e) => setApproverId(e.target.value)}
          style={{ padding: "6px 12px", border: "1px solid #ddd", borderRadius: 4 }} />
      </div>

      <div style={{ background: "#fff", borderRadius: 8, boxShadow: "0 1px 4px rgba(0,0,0,.08)", overflow: "hidden" }}>
        <table style={{ width: "100%", borderCollapse: "collapse", fontSize: 14 }}>
          <thead>
            <tr style={{ background: "#f8f9fa" }}>
              {["リポジトリ", "PR#", "状態", "レビュー", "CI", "承認者", "操作"].map((h) => (
                <th key={h} style={{ padding: "12px 16px", textAlign: "left", fontWeight: 600, color: "#555", borderBottom: "1px solid #eee" }}>{h}</th>
              ))}
            </tr>
          </thead>
          <tbody>
            {isLoading && <tr><td colSpan={7} style={{ padding: 24, textAlign: "center", color: "#999" }}>読み込み中...</td></tr>}
            {data?.map((pr) => (
              <tr key={pr.id} style={{ borderBottom: "1px solid #f0f0f0" }}>
                <td style={{ padding: "12px 16px", fontFamily: "monospace", fontSize: 13 }}>{pr.repo}</td>
                <td style={{ padding: "12px 16px" }}>
                  {pr.pr_url ? (
                    <a href={pr.pr_url} target="_blank" rel="noreferrer" style={{ color: "#6c8ef5" }}>#{pr.pr_number}</a>
                  ) : pr.pr_number ? `#${pr.pr_number}` : "-"}
                </td>
                <td style={{ padding: "12px 16px" }}><Badge label={pr.state} /></td>
                <td style={{ padding: "12px 16px" }}><Badge label={pr.review_state} /></td>
                <td style={{ padding: "12px 16px" }}><Badge label={pr.ci_state} /></td>
                <td style={{ padding: "12px 16px", color: "#666" }}>{pr.approved_by || "-"}</td>
                <td style={{ padding: "12px 16px" }}>
                  {!pr.approved_by && (
                    <button onClick={() => approve.mutate(pr.id)}
                      style={{ padding: "4px 12px", background: "#2e7d32", color: "#fff", border: "none", borderRadius: 4, cursor: "pointer", fontSize: 13 }}>
                      承認
                    </button>
                  )}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
