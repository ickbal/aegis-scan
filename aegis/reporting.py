"""Aegis Enterprise Reporting Module"""

import json
from typing import List, Dict
from datetime import datetime

class SecurityReport:
    def __init__(self, contract_name: str):
        self.contract = contract_name
        self.findings: List[Dict] = []
        self.timestamp = datetime.now().isoformat()
    
    def add_finding(self, severity: str, category: str, description: str):
        self.findings.append({
            'id': f'AG-{len(self.findings)+1:03d}',
            'severity': severity,
            'category': category,
            'description': description,
            'timestamp': self.timestamp
        })
    
    def to_markdown(self) -> str:
        md = f"# Security Report: {self.contract}\n\n"
        md += f"**Generated:** {self.timestamp}\n\n"
        md += f"## Findings ({len(self.findings)})\n\n"
        for f in self.findings:
            md += f"### {f['id']}: {f['category']}\n"
            md += f"- **Severity:** {f['severity']}\n"
            md += f"- {f['description']}\n\n"
        return md
    
    def to_json(self) -> str:
        return json.dumps({
            'contract': self.contract,
            'generated': self.timestamp,
            'findings': self.findings
        }, indent=2)
