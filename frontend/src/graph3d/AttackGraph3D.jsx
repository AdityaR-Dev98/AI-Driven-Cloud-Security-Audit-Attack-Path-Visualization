import ForceGraph3D from "react-force-graph-3d";
import { useEffect, useState } from "react";
import { getGraphData } from "../api/graph";

export default function AttackGraph3D() {
  const [data, setData] = useState(null);

  useEffect(() => {
    getGraphData().then((d) => {
      console.log("GRAPH DATA:", d);
      setData(d);
    });
  }, []);

  if (!data || !data.nodes || !data.links) {
    return (
      <p className="text-gray-600 p-6">
        No attack graph generated. Run a scan first.
      </p>
    );
  }

  return (
    <div className="w-full h-[650px] bg-white rounded-xl shadow-md p-4">
      <ForceGraph3D
        graphData={data}
        
        /* Node Styling */
        nodeAutoColorBy="group"
        nodeLabel="id"
        nodeRelSize={6}
        
        /* Link Styling */
        linkWidth={1.2}
        linkDirectionalParticles={2}
        linkDirectionalParticleSpeed={0.002}
        
        /* Background */
        backgroundColor="#ffffff"

        /* Hover Tooltip */
        onNodeHover={(node) => {
          if (node) {
            const tooltip = `${node.id}${
              node.type ? ` (${node.type})` : ""
            }`;
            document.title = tooltip; // lightweight tooltip
          } else {
            document.title = "Attack Graph";
          }
        }}
      />
    </div>
  );
}
