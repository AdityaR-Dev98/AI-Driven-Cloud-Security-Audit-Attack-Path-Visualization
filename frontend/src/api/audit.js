export async function runScan(mock = true) {
  const res = await fetch(`/api/scan/aws?mock=${mock}`);
  return res.json();
}

export async function getFindings() {
  const res = await fetch(`/api/findings/aws`);
  return res.json();
}

export async function getCompliance() {
  const res = await fetch(`/api/compliance/aws`);
  return res.json();
}
