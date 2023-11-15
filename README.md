# Aegis: Advanced Smart Contract Security Scanner

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)

Enterprise-grade symbolic execution engine for Ethereum smart contracts with multi-chain EVM support and MEV vulnerability detection.

Built for security auditors who need deep protocol analysis across L1 and L2 networks.

## Features

### 🔗 Multi-Chain Symbolic Execution
- Native support for Ethereum, Arbitrum, Optimism, Base, and Polygon
- Chain-specific validation rules (ArbSys, Bedrock compatibility)
- Cross-chain deployment safety checks

### 🤖 MEV Vulnerability Detection
- Automated sandwich attack pattern recognition
- Flash loan vector identification
- Oracle manipulation detection
- Liquidation pathway analysis

### 📊 Enterprise Reporting
- Markdown audit reports (GitHub-compatible)
- JSON export for CI/CD integration
- CVSS-style severity scoring
- Finding categorization and remediation hints

## Installation

```bash
git clone https://github.com/YOUR_USERNAME/aegis-scan.git
cd aegis-scan
pip install -r requirements.txt
```

## Quick Start

```python
from aegis import MultiChainExecutor, MEVDetector, SecurityReport

# Analyze contract on Arbitrum
executor = MultiChainExecutor('arbitrum')
issues = executor.validate_cross_chain(contract_bytecode)

# Detect MEV patterns
detector = MEVDetector()
mev_findings = detector.analyze(contract_bytecode)

# Generate report
report = SecurityReport('MyContract')
report.add_finding('High', 'MEV', 'Sandwich attack vector in swap function')
print(report.to_markdown())
```

## Architecture

Aegis extends symbolic execution with real-world security concerns:

- **chains.py**: Multi-chain configuration and L2-specific validations
- **mev.py**: MEV pattern detection and attack simulation
- **reporting.py**: Enterprise-grade audit documentation

## Development

Developed at Security Labs Malaysia (2023-2024) based on insights from auditing 50+ DeFi protocols across multiple chains.

Research focus areas:
- L1/L2 execution differences and security implications
- MEV extraction in DEX and lending protocols
- Cross-chain bridge vulnerability patterns

## Author

**Ahmad Rizal** - Blockchain Security Engineer  
Kuala Lumpur, Malaysia

## License

MIT License
