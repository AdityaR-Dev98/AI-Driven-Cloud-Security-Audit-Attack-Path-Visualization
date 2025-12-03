import ForceGraph2D from "react-force-graph-2d";

export default function AttackGraph2D({ data }) {
  return (
    <div className="w-full h-[500px] bg-white rounded-lg shadow-md">
      <ForceGraph2D
        graphData={data}
        nodeAutoColorBy="group"
      />
    </div>
  );
}
