export default function MetricBox({ number, label }) {
  return (
    <div className="bg-white p-5 border rounded-lg shadow-sm text-center">
      <p className="text-3xl font-bold text-blue-700">{number}</p>
      <p className="text-sm text-gray-500">{label}</p>
    </div>
  );
}
