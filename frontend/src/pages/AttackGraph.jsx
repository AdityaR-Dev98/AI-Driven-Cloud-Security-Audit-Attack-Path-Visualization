import AttackGraph3D from "../graph3d/AttackGraph3D";

export default function AttackGraph() {
  return (
    <div className="p-8 bg-gray-50 min-h-screen flex flex-col items-center">
      <h1 className="text-3xl font-bold text-blue-900 mb-8">
        Attack Graph Visualization
      </h1>

      <div className="w-full max-w-6xl"> 
        <AttackGraph3D />
      </div>
    </div>
  );
}
