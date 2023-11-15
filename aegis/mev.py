"""Aegis MEV Detection Module"""

from typing import List, Dict

class MEVDetector:
    PATTERNS = {
        'sandwich': ['swap', 'exchange', 'trade'],
        'flash_loan': ['flashLoan', 'flashloan'],
        'liquidation': ['liquidate'],
        'oracle': ['getPrice', 'oracle']
    }
    
    def analyze(self, bytecode: bytes) -> List[dict]:
        findings = []
        for pattern, signatures in self.PATTERNS.items():
            for sig in signatures:
                if sig.encode() in bytecode:
                    findings.append({
                        'pattern': pattern,
                        'severity': 'high' if pattern in ['flash_loan', 'oracle'] else 'medium'
                    })
        return findings
