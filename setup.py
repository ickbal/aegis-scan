from setuptools import setup, find_packages

setup(
    name='aegis-scan',
    version='2.0.0',
    description='Advanced Smart Contract Security Scanner with Multi-Chain Support',
    author='Ahmad Rizal',
    author_email='ahmad.rizal@securitylabs.my',
    packages=find_packages(),
    python_requires='>=3.9',
    install_requires=[
        'z3-solver>=4.12.0',
        'eth-utils>=2.0.0',
        'py-solc-x>=1.12.0',
    ],
    entry_points={
        'console_scripts': [
            'aegis=aegis.cli:main',
        ],
    },
)
