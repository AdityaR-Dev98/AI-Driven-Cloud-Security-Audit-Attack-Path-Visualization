export default function SeverityBadge({ level }) {
  const colors = {
    low: "bg-green-100 text-green-700",
    medium: "bg-yellow-100 text-yellow-700",
    high: "bg-red-100 text-red-700",
    critical: "bg-purple-100 text-purple-700"
  };

  return (
    <span className={`px-3 py-1 rounded-md text-sm font-medium ${colors[level]}`}>
      {level.toUpperCase()}
    </span>
  );
}
