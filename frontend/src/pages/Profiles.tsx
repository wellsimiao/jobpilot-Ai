import { useEffect, useState } from "react";
import { api } from "../api/api";
import { Link } from "react-router-dom";

export default function Profiles() {
  const [profiles, setProfiles] = useState([]);

  useEffect(() => {
    api.get("/profiles").then(res => setProfiles(res.data));
  }, []);

  return (
    <div style={{ padding: 20 }}>
      <h2>Perfis</h2>
      <Link to="/profiles/create">+ Criar Perfil</Link>

      <ul>
        {profiles.map((p: any) => (
          <li key={p.id}>
            <strong>{p.nome}</strong> — {p.cargo}
          </li>
        ))}
      </ul>
    </div>
  );
}
