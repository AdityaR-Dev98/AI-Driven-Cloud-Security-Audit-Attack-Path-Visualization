import { useEffect, useState } from "react";
import Card from "../components/Card";
import MetricBox from "../components/MetricBox";
import SeverityPieChart from "../charts/SeverityPieChart";
import ComplianceBarChart from "../charts/ComplianceBarChart";
import MLScoreGauge from "../charts/MLScoreGauge";
import { runScan, getFindings } from "../api/audit";

export default function Dashboard() {
  const [data, setData] = useState(null);
  const [mlScore, setMlScore] = useState(0);

  useEffect(() => {
    runScan(true).then(setData);

    // Fetch ML risk score average
    getFindings().then((list) => {
      if (list.length > 0) {
        const avg =
          list.reduce((a, b) => a + (b.ml_risk_score || 0), 0) / list.length;
        setMlScore(Math.round(avg));
      }
    });
  }, []);

  if (!data) return <p>Loading...</p>;

  const severityBreakdown = [
    { severity: "Low", value: 3 },
    { severity: "Medium", value: 6 },
    { severity: "High", value: 2 },
  ];

  const complianceData = Object.entries(data.compliance_violations).map(
    ([fw, count]) => ({ framework: fw, count })
  );

  return (
    <div className="p-8 space-y-10 bg-gray-50 min-h-screen">

      {/* ==== TOP METRICS WITH ML GAUGE ==== */}
      <div className="grid grid-cols-4 gap-6">
        <MetricBox number={data.resources_collected} label="Resources Scanned" />
        <MetricBox number={data.findings_detected} label="Findings" />
        <MetricBox
          number={Object.values(data.compliance_violations).reduce((a, b) => a + b, 0)}
          label="Compliance Violations"
        />

        {/* ML RISK GAUGE */}
        <Card title="ML Risk Score">
          <MLScoreGauge score={mlScore} />
        </Card>
      </div>

      {/* ==== CHARTS SECTION ==== */}
      <div className="grid grid-cols-2 gap-8">
        <Card title="Severity Distribution">
          <SeverityPieChart data={severityBreakdown} />
        </Card>

        <Card title="Compliance Violations">
          <ComplianceBarChart data={complianceData} />
        </Card>
      </div>

    </div>
  );
}
