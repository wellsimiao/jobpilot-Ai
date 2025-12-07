export default function Topbar() {
  return (
    <header className="h-16 bg-white flex items-center justify-between px-6 border-b shadow-sm">
      <h1 className="font-semibold text-lg">Visão Geral</h1>

      <div className="flex items-center gap-3">
        <div className="w-10 h-10 bg-gray-300 rounded-full" />
      </div>
    </header>
  );
}
