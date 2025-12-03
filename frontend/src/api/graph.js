export async function getGraphData() {
  const res = await fetch("/api/attack-graph/aws/json");
  return res.json();
}

export async function getStaticGraph() {
  const res = await fetch("/api/attack-graph/aws/static");
  return res.json();
}

export async function getInteractiveGraph() {
  const res = await fetch("/api/attack-graph/aws/interactive");
  return res.json();
}
