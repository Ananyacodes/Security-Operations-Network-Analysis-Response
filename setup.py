"""
SONAR - Digital Forensics and Security Analysis Toolkit
Setup script for package installation and distribution
"""

from setuptools import setup, find_packages
from pathlib import Path
import os

# Read the contents of README file
this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text(encoding='utf-8') if (this_directory / "README.md").exists() else ""

# Read requirements
requirements = []
if (this_directory / "requirements.txt").exists():
    with open(this_directory / "requirements.txt", 'r', encoding='utf-8') as f:
        requirements = [line.strip() for line in f if line.strip() and not line.startswith('#')]

# Version information
__version__ = "0.1.0"

setup(
    name="sonar-forensics",
    version=__version__,
    author="SONAR Team",
    author_email="team@sonar-forensics.org",
    description="Advanced digital forensics and security analysis toolkit combining Python and Rust",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/your-org/sonar",
    project_urls={
        "Bug Tracker": "https://github.com/your-org/sonar/issues",
        "Documentation": "https://sonar-forensics.readthedocs.io/",
        "Source Code": "https://github.com/your-org/sonar",
    },
    packages=find_packages(exclude=["tests*", "docs*"]),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Information Technology",
        "Intended Audience :: Legal Industry",
        "Intended Audience :: Science/Research",
        "Topic :: Security",
        "Topic :: Scientific/Engineering :: Information Analysis",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Rust",
        "Operating System :: OS Independent",
        "Environment :: Console",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    extras_require={
        "dev": [
            "pytest>=6.2.0",
            "pytest-cov>=2.12.0",
            "black>=21.6.0",
            "flake8>=3.9.0",
            "mypy>=0.910",
            "isort>=5.9.0",
        ],
        "docs": [
            "sphinx>=4.1.0",
            "sphinx-rtd-theme>=0.5.0",
            "sphinx-autodoc-typehints>=1.12.0",
        ],
        "network": [
            "pyshark>=0.4.0",
            "dpkt>=1.9.0",
            "scapy>=2.4.0",
        ],
        "gpu": [
            "torch-audio>=0.9.0",
            "cupy>=9.0.0",
        ],
        "web": [
            "Flask>=2.3.0",
            "Flask-SocketIO>=5.3.0",
            "Werkzeug>=2.3.0",
            "gunicorn>=21.2.0",
            "eventlet>=0.33.0",
        ],
        "full": [
            "pytest>=6.2.0",
            "pytest-cov>=2.12.0",
            "black>=21.6.0",
            "flake8>=3.9.0",
            "mypy>=0.910",
            "isort>=5.9.0",
            "sphinx>=4.1.0",
            "sphinx-rtd-theme>=0.5.0",
            "torch-audio>=0.9.0",
            "Flask>=2.3.0",
            "Flask-SocketIO>=5.3.0",
            "gunicorn>=21.2.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "sonar=core_python.cli:main",
            "sonar-analyze=core_python.cli:main",
        ],
    },
    include_package_data=True,
    package_data={
        "sonar": [
            "*.md",
            "*.txt",
            "*.yaml",
            "*.yml",
            "*.toml",
        ],
        "bindings": [
            "*.pyi",
            "*.so",
            "*.dll",
            "*.dylib",
        ],
        "engine_rust": [
            "target/release/*",
            "Cargo.toml",
        ],
    },
    zip_safe=False,
    keywords=[
        "forensics",
        "security",
        "steganography", 
        "cryptography",
        "malware-analysis",
        "digital-forensics",
        "incident-response",
        "cybersecurity",
        "rust",
        "python",
    ],
    platforms=["any"],
    license="MIT",
    
    # Custom commands for building Rust components
    cmdclass={
        # Add custom build commands here if needed
    },
    
    # Rust extension configuration (if using setuptools-rust)
    # rust_extensions=[
    #     RustExtension(
    #         "sonar.engine_rust",
    #         path="engine_rust/Cargo.toml",
    #         binding=Binding.PyO3,
    #     )
    # ],
    
    # Data files to be installed outside of the package
    data_files=[
        ("share/sonar/configs", ["pyproject.toml"]),
        ("share/sonar/docs", []),  # Documentation files would go here
    ],
)