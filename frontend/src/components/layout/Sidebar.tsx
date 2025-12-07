import { Home, User, Briefcase, Send, Settings } from "lucide-react";
import { Link, useLocation } from "react-router-dom";

const nav = [
  { to: "/", label: "Dashboard", icon: <Home size={18} /> },
  { to: "/profiles", label: "Perfis", icon: <User size={18} /> },
  { to: "/jobs", label: "Vagas", icon: <Briefcase size={18} /> },
  { to: "/applications", label: "Candidaturas", icon: <Send size={18} /> },
  { to: "/settings", label: "Configurações", icon: <Settings size={18} /> }
];

export default function Sidebar() {
  const { pathname } = useLocation();

  return (
    <aside className="w-60 bg-white shadow-xl border-r">
      <div className="p-6 text-2xl font-bold text-blue-600">JobPilot AI</div>

      <nav className="px-4 space-y-2">
        {nav.map((item) => (
          <Link
            key={item.to}
            to={item.to}
            className={`flex items-center px-3 py-2 rounded-xl text-sm font-medium 
              transition-all hover:bg-blue-50 ${
                pathname === item.to ? "bg-blue-100 text-blue-700" : "text-gray-700"
              }`}
          >
            <span className="mr-3">{item.icon}</span>
            {item.label}
          </Link>
        ))}
      </nav>
    </aside>
  );
}
