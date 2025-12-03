from fastapi import APIRouter
import json
import os

from app.collectors.collector_manager import collect_all
from app.analyzer.rules_engine import run_rules_engine, save_findings_to_file

from app.ml.model_training import train_model
from app.ml.scoring import score_findings

from app.compliance.mapping_engine import apply_compliance, compliance_summary

from app.graph.builder import AttackGraphBuilder
from app.graph.visualize_static import save_static_graph
from app.graph.visualize_interactive import export_interactive_graph
from app.graph.d3_exporter import export_for_d3

from app.reports.pdf_report import generate_pdf_report
from app.reports.html_report import generate_html_report
from app.reports.csv_exporter import export_csv

router = APIRouter()

@router.get("/scan/aws")
def run_aws_scan(mock: bool = False):
    raw = collect_all(mock=mock)
    if "error" in raw:
        return {"status": "error", "details": raw["error"]}

    aws_data = raw["aws"]
    findings = run_rules_engine(aws_data)

    if not findings:
        save_findings_to_file([])
        return {
            "status": "completed",
            "resources_collected": len(aws_data),
            "findings_detected": 0,
            "compliance_violations": {}
        }

    train_model(findings)
    findings = score_findings(findings)
    findings = apply_compliance(findings)
    summary = compliance_summary(findings)

    save_findings_to_file(findings)

    return {
        "status": "completed",
        "resources_collected": len(aws_data),
        "findings_detected": len(findings),
        "compliance_violations": summary
    }

@router.get("/attack-graph/aws")
def build_attack_graph():
    raw = collect_all()
    aws_data = raw["aws"]
    builder = AttackGraphBuilder()
    builder.build_from_aws(aws_data)
    graph_data = builder.export_networkx_json()
    builder.push_to_neo4j()
    return {
        "status": "graph_built",
        "total_nodes": len(graph_data["nodes"]),
        "total_edges": len(graph_data["links"])
    }

@router.get("/attack-graph/aws/json")
def get_d3_graph():
    filepath = "app/data/attack_graph_d3.json"
    if os.path.exists(filepath):
        with open(filepath) as f:
            return json.load(f)

    raw = collect_all()
    aws_data = raw["aws"]
    builder = AttackGraphBuilder()
    builder.build_from_aws(aws_data)
    return export_for_d3(builder.G)

@router.get("/attack-graph/aws/static")
def generate_static():
    raw = collect_all()
    aws_data = raw["aws"]
    builder = AttackGraphBuilder()
    builder.build_from_aws(aws_data)
    save_static_graph(builder.G)
    return {"status": "static_graph_saved", "path": "app/data/attack_graph.png"}

@router.get("/attack-graph/aws/interactive")
def generate_interactive():
    raw = collect_all()
    aws_data = raw["aws"]
    builder = AttackGraphBuilder()
    builder.build_from_aws(aws_data)
    export_interactive_graph(builder.G)
    return {"status": "html_graph_saved", "path": "app/data/attack_graph_interactive.html"}

@router.get("/findings/aws")
def get_aws_findings():
    filepath = "app/data/findings/aws_findings.json"
    if not os.path.exists(filepath):
        return {"status": "no_findings", "message": "Run /scan/aws first."}
    with open(filepath) as f:
        return json.load(f)

@router.get("/compliance/aws")
def get_compliance():
    path = "app/data/findings/aws_findings.json"
    if not os.path.exists(path):
        return {"status": "no_findings", "message": "Run /scan/aws first."}
    with open(path) as f:
        findings = json.load(f)
    summary = compliance_summary(findings)
    return {
        "total_framework_controls_hit": len(summary),
        "control_violations": summary
    }


from fastapi.responses import FileResponse

@router.get("/report/pdf")
def get_pdf_report():
    path = "app/data/findings/aws_findings.json"
    if not os.path.exists(path):
        return {"status": "no_findings"}

    with open(path) as f:
        findings = json.load(f)

    summary = compliance_summary(findings)
    pdf_path = generate_pdf_report(findings, summary)

    return FileResponse(pdf_path, media_type="application/pdf", filename="cloud_audit_report.pdf")


@router.get("/report/html")
def get_html_report():
    path = "app/data/findings/aws_findings.json"
    if not os.path.exists(path):
        return {"status": "no_findings"}

    with open(path) as f:
        findings = json.load(f)

    summary = compliance_summary(findings)
    html_path = generate_html_report(findings, summary)

    return FileResponse(html_path, media_type="text/html", filename="cloud_audit_report.html")


@router.get("/report/csv")
def get_csv_report():
    path = "app/data/findings/aws_findings.json"
    if not os.path.exists(path):
        return {"status": "no_findings"}

    with open(path) as f:
        findings = json.load(f)

    csv_path = export_csv(findings)

    return FileResponse(csv_path, media_type="text/csv", filename="cloud_audit_findings.csv")

from app.dashboard_api.aws_identity import router as identity_router
router.include_router(identity_router)
