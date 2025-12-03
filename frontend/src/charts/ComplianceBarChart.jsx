import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  CartesianGrid,
  ResponsiveContainer
} from "recharts";

export default function ComplianceBarChart({ data }) {
  return (
    <div className="w-full h-72">
      <ResponsiveContainer width="100%" height="100%">
        <BarChart data={data}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="framework" />
          <YAxis />
          <Tooltip />
          <Bar dataKey="count" fill="#1E3A8A" />
        </BarChart>
      </ResponsiveContainer>
    </div>
  );
}
