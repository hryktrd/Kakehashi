const COLORS: Record<string, { bg: string; color: string }> = {
  low: { bg: "#e6f4ea", color: "#1b7940" },
  medium: { bg: "#fff3cd", color: "#856404" },
  high: { bg: "#fde8e8", color: "#c62828" },
  critical: { bg: "#f3e5f5", color: "#7b1fa2" },
  pending: { bg: "#e3f2fd", color: "#1565c0" },
  running: { bg: "#e8f5e9", color: "#2e7d32" },
  success: { bg: "#e8f5e9", color: "#2e7d32" },
  failed: { bg: "#fde8e8", color: "#c62828" },
  cancelled: { bg: "#f5f5f5", color: "#616161" },
  draft: { bg: "#f3f3f3", color: "#555" },
  approved: { bg: "#e6f4ea", color: "#1b7940" },
  waiting_clarification: { bg: "#fff8e1", color: "#f57f17" },
};

export function Badge({ label }: { label: string }) {
  const style = COLORS[label] ?? { bg: "#eee", color: "#444" };
  return (
    <span style={{ padding: "2px 8px", borderRadius: 12, fontSize: 12, fontWeight: 600, background: style.bg, color: style.color }}>
      {label}
    </span>
  );
}
