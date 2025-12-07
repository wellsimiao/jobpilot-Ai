import { useEffect, useState } from "react";
import { api } from "../api/api";

export default function Jobs() {
  const [jobs, setJobs] = useState([]);

  useEffect(() => {
    api.get("/jobs").then(r => setJobs(r.data));
  }, []);

  return (
    <div style={{ padding: 20 }}>
      <h2>Vagas</h2>

      {jobs.map((j: any) => (
        <div key={j.id} style={{ marginBottom: 20 }}>
          <strong>{j.title}</strong> — {j.empresa} <br />
          <button
            onClick={async () => {
              const profileId = prompt("Informe o ID do perfil");
              const res = await api.post(`/jobs/${j.id}/auto-apply`, { profileId });
              alert("Resultado: " + JSON.stringify(res.data, null, 2));
            }}
          >
            Auto-Aplicar
          </button>
        </div>
      ))}
    </div>
  );
}
