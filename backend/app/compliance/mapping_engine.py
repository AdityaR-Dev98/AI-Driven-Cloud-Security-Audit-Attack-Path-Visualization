import json
import os

class ComplianceMapper:
    def __init__(self, folder="app/compliance"):
        self.mapping = {}
        for file in os.listdir(folder):
            if file.endswith(".json"):
                path = os.path.join(folder, file)
                with open(path) as f:
                    data = json.load(f)
                    self.mapping.update(data)

    def map(self, description):
        desc = description.lower()
        matches = []
        for framework, rules in self.mapping.items():
            for keyword in rules.get("keywords", []):
                if keyword.lower() in desc:
                    matches.append({
                        "framework": framework,
                        "control": rules.get("control"),
                        "keyword": keyword
                    })
        return matches


def apply_compliance(findings):
    mapper = ComplianceMapper()
    out = []
    for f in findings:
        comp = mapper.map(f["description"])
        f["compliance"] = comp
        out.append(f)
    return out


def compliance_summary(findings):
    summary = {}
    for f in findings:
        for c in f.get("compliance", []):
            fw = c["framework"]
            summary[fw] = summary.get(fw, 0) + 1
    return summary
