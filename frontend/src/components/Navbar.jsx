import { Link } from "react-router-dom";

export default function Navbar() {
  return (
    <nav className="bg-white shadow-md px-6 py-4 flex justify-between items-center">
      <h1 className="text-2xl font-bold text-blue-900 tracking-wide">
        Cloud Security Audit Dashboard
      </h1>

      <div className="flex gap-6 text-gray-700 font-medium">
        <Link to="/">Dashboard</Link>
        <Link to="/findings">Findings</Link>
        <Link to="/compliance">Compliance</Link>
        <Link to="/attack-graph">Attack Graph</Link>
        <Link to="/reports">Reports</Link>
      </div>
    </nav>
  );
}

