import { Card, CardContent } from "@/components/ui/card";
import { Briefcase, Send, User } from "lucide-react";

export default function Dashboard() {
  const stats = [
    { label: "Perfis cadastrados", value: 3, icon: <User /> },
    { label: "Vagas encontradas", value: 148, icon: <Briefcase /> },
    { label: "Candidaturas enviadas", value: 27, icon: <Send /> },
  ];

  return (
    <div className="space-y-6">
      <h2 className="text-xl font-semibold">Automação inteligente de candidaturas.JobPilot AI</h2>

      <div className="grid grid-cols-3 gap-6">
        {stats.map((s, i) => (
          <Card key={i} className="shadow-md">
            <CardContent className="flex items-center gap-4 p-6">
              <div className="p-3 bg-blue-100 rounded-xl text-blue-600">{s.icon}</div>
              <div>
                <h3 className="text-2xl font-bold">{s.value}</h3>
                <p className="text-sm text-gray-500">{s.label}</p>
              </div>
            </CardContent>
          </Card>
        ))}
      </div>
    </div>
  );
}

