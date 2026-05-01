import { useQuery } from "@tanstack/react-query";
import { fetchIssues } from "../api/issues";
import { fetchJobs } from "../api/jobs";
import { fetchPRs } from "../api/prs";

function Stat({ label, value, color }: { label: string; value: number; color: string }) {
  return (
    <div style={{ background: "#fff", borderRadius: 8, padding: 24, flex: 1, boxShadow: "0 1px 4px rgba(0,0,0,.08)" }}>
      <div style={{ fontSize: 32, fontWeight: 700, color }}>{value}</div>
      <div style={{ fontSize: 14, color: "#666", marginTop: 4 }}>{label}</div>
    </div>
  );
}

export function Dashboard() {
  const issues = useQuery({ queryKey: ["issues"], queryFn: fetchIssues });
  const jobs = useQuery({ queryKey: ["jobs"], queryFn: fetchJobs });
  const prs = useQuery({ queryKey: ["prs"], queryFn: fetchPRs });

  const runningJobs = jobs.data?.filter((j) => j.state === "running").length ?? 0;
  const pendingApproval = jobs.data?.filter((j) => j.state === "waiting_clarification").length ?? 0;
  const openPRs = prs.data?.filter((p) => p.state === "draft" || p.state === "open").length ?? 0;

  return (
    <div>
      <h1 style={{ marginBottom: 24, fontSize: 24, fontWeight: 700 }}>ダッシュボード</h1>
      <div style={{ display: "flex", gap: 16, marginBottom: 32 }}>
        <Stat label="取り込み済み課題" value={issues.data?.length ?? 0} color="#6c8ef5" />
        <Stat label="実行中ジョブ" value={runningJobs} color="#2e7d32" />
        <Stat label="承認待ち" value={pendingApproval} color="#f57f17" />
        <Stat label="オープン PR" value={openPRs} color="#7b1fa2" />
      </div>
      <div style={{ background: "#fff", borderRadius: 8, padding: 24, boxShadow: "0 1px 4px rgba(0,0,0,.08)" }}>
        <h2 style={{ fontSize: 18, marginBottom: 16 }}>最近のジョブ</h2>
        {jobs.data?.slice(0, 5).map((j) => (
          <div key={j.id} style={{ padding: "8px 0", borderBottom: "1px solid #f0f0f0", fontSize: 14 }}>
            <span style={{ color: "#666" }}>{j.id.slice(0, 8)}</span>
            {" — "}
            <strong>{j.state}</strong>
            {j.branch_name && <span style={{ marginLeft: 8, color: "#999", fontFamily: "monospace" }}>{j.branch_name}</span>}
          </div>
        ))}
      </div>
    </div>
  );
}
