import { useState } from "react";
import { api } from "../api/api";
import { useNavigate } from "react-router-dom";

export default function CreateProfile() {
  const nav = useNavigate();
  const [nome, setNome] = useState("");
  const [cargo, setCargo] = useState("");

  const submit = async () => {
    await api.post("/profiles", {
      nome,
      cargo,
      consent: { autoApply: true }
    });

    nav("/profiles");
  };

  return (
    <div style={{ padding: 20 }}>
      <h2>Novo Perfil</h2>

      <input placeholder="Nome" value={nome} onChange={e => setNome(e.target.value)} /><br /><br />
      <input placeholder="Cargo" value={cargo} onChange={e => setCargo(e.target.value)} /><br /><br />

      <button onClick={submit}>Salvar</button>
    </div>
  );
}
