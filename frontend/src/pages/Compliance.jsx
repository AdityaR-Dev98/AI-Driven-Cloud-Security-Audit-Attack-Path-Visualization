import { useEffect, useState } from "react";
import { getCompliance } from "../api/audit";
import Card from "../components/Card";

export default function Compliance() {
  const [data, setData] = useState(null);

  useEffect(() => {
    getCompliance().then(setData);
  }, []);

  if (!data) return <p>Loading...</p>;

  return (
    <div className="p-8 bg-gray-50 min-h-screen space-y-6">
      <h1 className="text-3xl font-bold text-blue-900">Compliance</h1>

      <Card title="Compliance Violations">
        {Object.entries(data.control_violations).map(([fw, count]) => (
          <p className="text-gray-700" key={fw}>
            <strong>{fw}:</strong> {count}
          </p>
        ))}
      </Card>
    </div>
  );
}
