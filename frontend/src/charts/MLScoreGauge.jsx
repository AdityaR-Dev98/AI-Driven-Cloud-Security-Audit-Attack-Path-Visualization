export default function MLScoreGauge({ score }) {
  return (
    <div className="text-center">
      <p className="text-6xl font-bold text-blue-800">{score}</p>
      <p className="text-sm text-gray-500">Machine Learning Risk Score</p>
    </div>
  );
}
