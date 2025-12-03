import { useEffect, useState } from "react";
import { getFindings } from "../api/audit";
import SeverityBadge from "../components/SeverityBadge";

export default function Findings() {
  const [list, setList] = useState([]);

  useEffect(() => {
    getFindings().then(setList);
  }, []);

  return (
    <div className="p-8 bg-gray-50 min-h-screen">
      <h1 className="text-3xl font-bold text-blue-900 mb-6">Findings</h1>

      <table className="w-full bg-white shadow-sm rounded-lg border">
        <thead className="text-left bg-gray-100">
          <tr>
            <th className="p-3">ID</th>
            <th className="p-3">Service</th>
            <th className="p-3">Issue</th>
            <th className="p-3">Severity</th>
            <th className="p-3">Resource</th>
          </tr>
        </thead>

        <tbody>
          {list.map((f) => (
            <tr key={f.id} className="border-t">
              <td className="p-3">{f.id}</td>
              <td className="p-3">{f.service}</td>
              <td className="p-3">{f.issue}</td>
              <td className="p-3"><SeverityBadge level={f.severity} /></td>
              <td className="p-3">{f.resource}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
