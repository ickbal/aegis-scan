"""Aegis: Advanced Smart Contract Security Scanner"""

__version__ = "2.0.0"
__author__ = "Ahmad Rizal"

from .chains import MultiChainExecutor, ChainConfig
from .mev import MEVDetector
from .reporting import SecurityReport

__all__ = ['MultiChainExecutor', 'ChainConfig', 'MEVDetector', 'SecurityReport']
