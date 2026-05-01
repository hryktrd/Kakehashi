import { Link, useLocation } from "react-router-dom";

const NAV_ITEMS = [
  { to: "/", label: "ダッシュボード" },
  { to: "/issues", label: "課題キュー" },
  { to: "/prs", label: "PR / レビュー" },
  { to: "/audit", label: "監査ログ" },
  { to: "/settings", label: "設定" },
];

const STYLES = {
  nav: { display: "flex", flexDirection: "column" as const, width: 200, minHeight: "100vh", background: "#1a1d2e", padding: "24px 0" },
  logo: { color: "#fff", fontSize: 20, fontWeight: 700, padding: "0 24px 32px" },
  link: (active: boolean): React.CSSProperties => ({
    display: "block", padding: "10px 24px", color: active ? "#fff" : "#9aa0b8",
    background: active ? "#2d3250" : "transparent", borderLeft: active ? "3px solid #6c8ef5" : "3px solid transparent",
    fontSize: 14, transition: "all .15s",
  }),
  main: { flex: 1, padding: 32 },
};

export function Layout({ children }: { children: React.ReactNode }) {
  const { pathname } = useLocation();
  return (
    <div style={{ display: "flex" }}>
      <nav style={STYLES.nav}>
        <div style={STYLES.logo}>Kakehashi</div>
        {NAV_ITEMS.map((item) => (
          <Link key={item.to} to={item.to} style={STYLES.link(pathname === item.to)}>
            {item.label}
          </Link>
        ))}
      </nav>
      <main style={STYLES.main}>{children}</main>
    </div>
  );
}
