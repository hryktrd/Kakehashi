import { useState } from "react";
import { useParams } from "react-router-dom";
import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import { fetchIssue } from "../api/issues";
import { fetchJobs, approveJob, startJob, cancelJob } from "../api/jobs";
import { Badge } from "../components/Badge";

export function IssueDetail() {
  const { id } = useParams<{ id: string }>();
  const qc = useQueryClient();
  const { data: issue } = useQuery({ queryKey: ["issue", id], queryFn: () => fetchIssue(id!) });
  const { data: jobs } = useQuery({ queryKey: ["jobs"], queryFn: fetchJobs });
  const [repo, setRepo] = useState("");
  const [vcs, setVcs] = useState("github");
  const [approverId, setApproverId] = useState("admin");

  const issueJobs = jobs?.filter((j) => j.issue_id === id) ?? [];

  const approve = useMutation({
    mutationFn: ({ jobId }: { jobId: string }) => approveJob(jobId, approverId),
    onSuccess: () => qc.invalidateQueries({ queryKey: ["jobs"] }),
  });

  const start = useMutation({
    mutationFn: ({ jobId }: { jobId: string }) => startJob(jobId, repo, vcs),
    onSuccess: () => qc.invalidateQueries({ queryKey: ["jobs"] }),
  });

  const cancel = useMutation({
    mutationFn: ({ jobId }: { jobId: string }) => cancelJob(jobId),
    onSuccess: () => qc.invalidateQueries({ queryKey: ["jobs"] }),
  });

  if (!issue) return <div style={{ padding: 32 }}>読み込み中...</div>;

  return (
    <div>
      <h1 style={{ fontSize: 22, fontWeight: 700, marginBottom: 8 }}>{issue.title}</h1>
      <div style={{ display: "flex", gap: 8, marginBottom: 24 }}>
        <Badge label={issue.source_type} />
        <Badge label={issue.risk_level} />
        <Badge label={issue.status} />
        {issue.priority && <Badge label={issue.priority} />}
      </div>

      <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 16, marginBottom: 24 }}>
        <div style={{ background: "#fff", borderRadius: 8, padding: 20, boxShadow: "0 1px 4px rgba(0,0,0,.08)" }}>
          <h3 style={{ marginBottom: 12, fontSize: 14, fontWeight: 600, color: "#555" }}>課題概要</h3>
          <pre style={{ fontSize: 13, whiteSpace: "pre-wrap", color: "#333", lineHeight: 1.6 }}>
            {issue.description || "(説明なし)"}
          </pre>
        </div>
        <div style={{ background: "#fff", borderRadius: 8, padding: 20, boxShadow: "0 1px 4px rgba(0,0,0,.08)" }}>
          <h3 style={{ marginBottom: 12, fontSize: 14, fontWeight: 600, color: "#555" }}>AI 分析</h3>
          {issue.ai_summary ? (
            <>
              <p style={{ fontSize: 13, marginBottom: 12, lineHeight: 1.6 }}>{issue.ai_summary}</p>
              {issue.clarification_questions.length > 0 && (
                <>
                  <h4 style={{ fontSize: 13, color: "#f57f17", marginBottom: 8 }}>確認が必要な点</h4>
                  <ul style={{ fontSize: 13, paddingLeft: 16 }}>
                    {issue.clarification_questions.map((q, i) => <li key={i} style={{ marginBottom: 4 }}>{q}</li>)}
                  </ul>
                </>
              )}
            </>
          ) : <p style={{ color: "#999", fontSize: 13 }}>分析未実施</p>}
        </div>
      </div>

      <div style={{ background: "#fff", borderRadius: 8, padding: 24, boxShadow: "0 1px 4px rgba(0,0,0,.08)" }}>
        <h3 style={{ marginBottom: 16, fontSize: 16, fontWeight: 600 }}>ジョブ</h3>
        <div style={{ display: "flex", gap: 8, marginBottom: 16, flexWrap: "wrap" }}>
          <input placeholder="承認者 ID" value={approverId} onChange={(e) => setApproverId(e.target.value)}
            style={{ padding: "6px 12px", border: "1px solid #ddd", borderRadius: 4 }} />
          <input placeholder="リポジトリ (owner/repo)" value={repo} onChange={(e) => setRepo(e.target.value)}
            style={{ padding: "6px 12px", border: "1px solid #ddd", borderRadius: 4, flex: 1 }} />
          <select value={vcs} onChange={(e) => setVcs(e.target.value)}
            style={{ padding: "6px 12px", border: "1px solid #ddd", borderRadius: 4 }}>
            <option value="github">GitHub</option>
            <option value="gitlab">GitLab</option>
          </select>
        </div>

        {issueJobs.map((job) => (
          <div key={job.id} style={{ border: "1px solid #eee", borderRadius: 8, padding: 16, marginBottom: 12 }}>
            <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
              <div>
                <span style={{ fontFamily: "monospace", fontSize: 13, color: "#666" }}>{job.id.slice(0, 8)}</span>
                {" "}
                <Badge label={job.state} />
                {" "}
                <Badge label={job.risk_level} />
              </div>
              <div style={{ display: "flex", gap: 8 }}>
                {job.state === "waiting_clarification" && (
                  <button onClick={() => approve.mutate({ jobId: job.id })}
                    style={{ padding: "4px 12px", background: "#2e7d32", color: "#fff", border: "none", borderRadius: 4, cursor: "pointer", fontSize: 13 }}>
                    承認
                  </button>
                )}
                {job.state === "approved" && (
                  <button onClick={() => start.mutate({ jobId: job.id })} disabled={!repo}
                    style={{ padding: "4px 12px", background: "#6c8ef5", color: "#fff", border: "none", borderRadius: 4, cursor: "pointer", fontSize: 13 }}>
                    実行開始
                  </button>
                )}
                {!["success", "failed", "cancelled"].includes(job.state) && (
                  <button onClick={() => cancel.mutate({ jobId: job.id })}
                    style={{ padding: "4px 12px", background: "#c62828", color: "#fff", border: "none", borderRadius: 4, cursor: "pointer", fontSize: 13 }}>
                    キャンセル
                  </button>
                )}
              </div>
            </div>
            {job.branch_name && (
              <div style={{ marginTop: 8, fontSize: 12, color: "#999", fontFamily: "monospace" }}>branch: {job.branch_name}</div>
            )}
            {job.failure_reason && (
              <div style={{ marginTop: 8, fontSize: 12, color: "#c62828" }}>{job.failure_reason}</div>
            )}
          </div>
        ))}
        {issueJobs.length === 0 && <p style={{ color: "#999", fontSize: 14 }}>ジョブなし</p>}
      </div>
    </div>
  );
}
