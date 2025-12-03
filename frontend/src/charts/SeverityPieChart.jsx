import { PieChart, Pie, Cell, Tooltip } from "recharts";

const COLORS = ["#1E3A8A", "#2563EB", "#60A5FA", "#93C5FD"];

export default function SeverityPieChart({ data }) {
  return (
    <PieChart width={360} height={260}>
      <Pie
        data={data}
        dataKey="value"
        nameKey="severity"
        cx="50%"
        cy="50%"
        outerRadius={90}
      >
        {data.map((_, i) => (
          <Cell key={i} fill={COLORS[i % COLORS.length]} />
        ))}
      </Pie>
      <Tooltip />
    </PieChart>
  );
}
