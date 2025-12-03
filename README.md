# 🔐 AI-Driven Cloud Security Audit, Misconfiguration Detection & Attack Path Visualization Platform

### 📌 Automatic Multi-Cloud Security Assessment • ML-Driven Risk Scoring • Compliance Mapping • 3D Attack Graph Visualizations

---

## 🚀 Overview
Modern cloud infrastructures face increasing security challenges due to complex configurations, scalable architectures, and rapid deployment cycles. **Misconfigurations remain the #1 cause of cloud data breaches**, exposing sensitive resources through publicly accessible storage, excessive IAM privileges, unencrypted databases and disabled security logging.

This platform provides an **end-to-end automated cloud security auditing system** that integrates:
- **Real-time AWS resource scanning**
- **Rule-based misconfiguration detection**
- **Machine learning-based risk scoring**
- **Compliance mapping (CIS, ISO 27001, NIST, PCI DSS, SOC 2)**
- **Interactive 3D attack graph visualization**
- **Auto-generated reports (PDF / HTML / CSV)**
- **Modern analytics dashboard (React + Tailwind + Recharts)**

Designed for academic research, enterprise cloud governance, SOC teams and cybersecurity engineering.

---

## 🧠 Key Features

| Feature | Description |
|--------|-------------|
| 🔍 Automated Resource Collection | Collects AWS S3, EC2, IAM, RDS, VPC, EKS, Lambda, CloudTrail using boto3 |
| 🛡 Misconfiguration Detection | Rule engine flags dangerous cloud configurations |
| 🤖 ML-Based Risk Scoring | RandomForest model generates ML risk score for findings |
| 🧾 Compliance Engine | Maps findings to CIS, ISO, NIST, PCI DSS, SOC 2 |
| 🌐 3D Attack Graph | Visualizes lateral movement paths & privilege escalation |
| 📊 Real-Time Dashboard | Interactive visualization of metrics and vulnerabilities |
| 📁 Report Generation | Export PDF, HTML, CSV reports |
| 🧪 Dual Mode | Switch between **mock mode** & **live AWS mode** |

---

## 📦 Tech Stack

### **Backend**
- FastAPI, Python
- boto3 (AWS APIs)
- scikit-learn (ML Engine)
- NetworkX / Neo4j (Attack Graph)
- ReportLab / Pandas (Reporting)

### **Frontend**
- React.js
- TailwindCSS
- Recharts
- React-Force-Graph-3D (Attack Path Visualization)
- Vite

---

## 🖥 Dashboards & Visual Analytics

| Component | Preview |
|----------|---------|
| 📊 Security Dashboard | Resource metrics, ML score, severity chart, compliance chart |
| 🧾 Findings Table | Lists all detected issues with severity badges |
| 📚 Compliance Report | Framework-wise control mapping summary |
| 🕸 3D Attack Graph | Interactive node relationships and attack vectors |
| 📥 Reports Page | Export PDF, HTML, CSV |

---
