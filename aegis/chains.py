"""Aegis Multi-Chain Support Module"""

from dataclasses import dataclass
from typing import Dict, List

@dataclass
class ChainConfig:
    chain_id: int
    name: str
    rpc_url: str
    block_time: int
    has_arbsys: bool = False
    has_optimism: bool = False

CHAINS = {
    'ethereum': ChainConfig(1, 'Ethereum', 'https://eth.llamarpc.com', 12),
    'arbitrum': ChainConfig(42161, 'Arbitrum', 'https://arb1.arbitrum.io/rpc', 1, has_arbsys=True),
    'optimism': ChainConfig(10, 'Optimism', 'https://mainnet.optimism.io', 2, has_optimism=True),
    'base': ChainConfig(8453, 'Base', 'https://mainnet.base.org', 2, has_optimism=True),
}

class MultiChainExecutor:
    def __init__(self, chain: str = 'ethereum'):
        self.config = CHAINS.get(chain, CHAINS['ethereum'])
    
    def validate_cross_chain(self, bytecode: bytes) -> List[dict]:
        issues = []
        for name, config in CHAINS.items():
            chain_id_bytes = config.chain_id.to_bytes(32, 'big')
            if chain_id_bytes in bytecode and name != self.config.name.lower():
                issues.append({'type': 'hardcoded_chain', 'severity': 'high'})
        return issues
