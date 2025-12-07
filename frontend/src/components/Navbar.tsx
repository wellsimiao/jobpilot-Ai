import { Link } from "react-router-dom";

export default function Navbar() {
  return (
    <nav style={{ padding: 20, background: "#222", color: "#fff" }}>
      <Link style={{ marginRight: 20, color: "#fff" }} to="/">Dashboard</Link>
      <Link style={{ marginRight: 20, color: "#fff" }} to="/profiles">Perfis</Link>
      <Link style={{ marginRight: 20, color: "#fff" }} to="/jobs">Vagas</Link>
    </nav>
  );
}
