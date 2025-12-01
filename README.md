# SONAR - Digital Forensics & Security Analysis Toolkit

<div align="center">

![SONAR Logo](https://img.shields.io/badge/SONAR-Forensics-2563eb?style=for-the-badge&logo=shield&logoColor=white)

[![Python](https://img.shields.io/badge/Python-3.8+-3776AB?logo=python&logoColor=white)](https://python.org)
[![Rust](https://img.shields.io/badge/Rust-1.70+-orange?logo=rust&logoColor=white)](https://rust-lang.org)
[![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?logo=docker&logoColor=white)](https://docker.com)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)
[![Tests](https://img.shields.io/badge/Tests-Passing-brightgreen)](tests/)

**Professional-grade digital forensics toolkit for cybersecurity professionals, investigators, and researchers**

[Quick Start](#quick-start) • [Documentation](#documentation) • [Features](#features) • [Docker](#docker-deployment) • [Examples](#examples)

</div>

---

## Overview

**SONAR** (Security Operations Network Analysis & Response) is a powerful, open-source digital forensics toolkit that combines Python's accessibility with Rust's performance. Designed for real-world cybersecurity investigations, SONAR provides enterprise-grade analysis capabilities for detecting hidden threats, analyzing suspicious files, and uncovering digital evidence.

### Why SONAR?

- **Battle-Tested Algorithms** - Implements proven forensics techniques from academic research
- **Hybrid Performance** - Python ease-of-use + Rust speed (10-100x faster)
- **Docker-Ready** - Zero-hassle deployment with containerization
- **Production-Ready** - Memory-safe, secure, handles files up to TB scale
- **Multi-Format Reports** - JSON, HTML, and PDF outputs for any workflow
- **Open Source** - MIT licensed, community-driven development

# Demo



https://github.com/user-attachments/assets/33c86d0e-e7f0-4e7b-9eb5-997cd81cb970


# Create virtual environment

# Install

### Directory Structure

docker-compose run -e SONAR_LOG_LEVEL=DEBUG sonar analyze /evidence/file.jpg
sonar-forensics:latest analyze /evidence/file.jpg

## Command Line Interface

sonar analyze ./evidence_folder/ --output ./my_reports/

### Advanced Options

# Verbose output with debugging

### Code Quality Tools

# SONAR — Digital Forensics & Security Analysis Toolkit

![SONAR](https://img.shields.io/badge/SONAR-Forensics-2563eb?style=for-the-badge&logo=shield&logoColor=white)

SONAR (Security Operations Network Analysis & Response) is an open-source digital forensics toolkit combining Python's ergonomics with Rust's performance. SONAR helps investigators detect hidden threats, analyze suspicious files, and produce professional reports for automation or human review.

--

Table of Contents

- Overview
- Why build SONAR?
- Features
- Quick start
- Docker deployment
- CLI & API
- Architecture
- Testing
- Development & Contributing
- License & Legal

--

## Overview

SONAR provides a unified interface for steganography detection, deepfake analysis, network forensics, and cryptographic inspection. The project is designed for real-world investigations and automation in SOC and incident response workflows.

## Why build SONAR?

- **The Problem**: Forensics tools are often fragmented, expensive, or difficult to automate.
- **The Solution**: SONAR provides a single, extensible toolkit with a Python CLI/API and an optional Rust engine for performance-critical modules.

Benefits:

- Unified CLI and Python API for integration and automation.
- Rust-powered engines for DSP, crypto, and large-file processing.
- JSON output for CI/CD; HTML/PDF for investigators and reports.
- Modular architecture — install only what you need.

## Target Users

- Incident responders and SOC teams
- Digital forensics investigators
- Security researchers and educators
- Automation engineers integrating forensics into pipelines

## Features

- Steganography detection: LSB analysis, histogram anomalies, entropy checks, multi-format support.
- Deepfake detection: multi-model ensemble, facial/tamporal inconsistency checks, confidence scoring.
- Digital forensics: file artifact extraction, timeline reconstruction, magic-byte identification, hashing.
- Cryptographic analysis: algorithm detection, entropy/key-strength estimation, vulnerability hints.
- Metadata extraction: EXIF, document properties, audio/video metadata, hidden-data discovery.
- Signal processing: frequency-domain analysis, statistical anomaly detection, SIMD optimizations in Rust.

## Quick start (summary)

Prerequisites: Docker (recommended) or Python 3.8+ and Rust 1.70+ for source builds.

1. Docker (recommended — fastest)

```powershell
git clone https://github.com/Ananyacodes/Security-Operations-Network-Analysis-Response.git
cd Security-Operations-Network-Analysis-Response
docker-compose build
docker-compose run --rm sonar analyze /evidence/suspicious_file.jpg --format json
```

2. pip install (simple)

```powershell
git clone https://github.com/Ananyacodes/Security-Operations-Network-Analysis-Response.git
cd Security-Operations-Network-Analysis-Response
pip install -e .
sonar analyze suspicious_file.jpg --format html
```

3. Full build (dev + max performance)

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
cd engine_rust && cargo build --release && cd ..
pip install -e .
```

## Docker deployment (summary)

- Build and analyze:

```powershell
docker-compose build
docker-compose run --rm sonar analyze /evidence/ --output /app/reports --format json
```

- Advanced: set `--memory` / `--cpus` in `docker-compose` or pass `-e SONAR_LOG_LEVEL=DEBUG` to run for debugging.

## Command-line interface (summary)

- Analyze file or directory: `sonar analyze <path>`
- Modes: `--mode stego|deepfake|full`
- Output formats: `--format json|html|pdf`
- Batch processing: provide a directory path and `--output` to collect reports.
- Useful flags: `--verbose`, `--threshold <float>`, `--output <dir>`

Examples:

```powershell
sonar analyze evidence/image.png --mode stego --format html
sonar analyze evidence/ --mode full --format json --output reports/
```

## Python API (summary)

Example: steganography detection

```python
from core_python import SteganographyDetector
det = SteganographyDetector()
res = det.analyze('image.png')
print(res['confidence_score'])
```

Rust engine usage (if available):

```python
from bindings import rust_engine
if rust_engine.initialized:
    # high-performance analysis
    pass
```

## Architecture

- Python core: CLI, orchestration, reporting templates
- Rust engine: DSP, crypto, forensics primitives (exposed via bindings)
- Bindings: PyO3 bridge connecting Python ↔ Rust implementations
- Output: JSON (automation), HTML (interactive), PDF (print/legal)

Project layout (high level):

```
core_python/   # CLI and Python detectors
bindings/      # PyO3 bindings and stubs
engine_rust/   # Rust modules (crypto, dsp, forensics)
tests/         # unit and integration tests
```

## Confidence scores — interpretation

- 0.0–0.3: Low suspicion — file likely clean
- 0.3–0.6: Medium suspicion — investigate further
- 0.6–0.85: High suspicion — likely contains hidden data
- 0.85–1.0: Very high — likely compromised

Common indicators: high entropy, LSB changes, metadata anomalies, statistical or histogram irregularities.

## Report formats

- JSON: machine-readable, CI/CD friendly
- HTML: human-readable with charts and visualizations
- PDF: print-ready, suitable for documentation and legal use

## Testing

Run tests locally or inside Docker:

```powershell
pytest
pytest --cov=core_python --cov=bindings --cov-report=html
docker-compose run --rm sonar pytest
```

## Development

1. Create a virtualenv and install dev deps: `pip install -e .[dev]`
2. Build Rust: `cd engine_rust && cargo build --release`
3. Format and lint: `black . && cargo fmt && flake8 && cargo clippy`
4. Add tests for new features and run `pytest`.

Contributing: see `CONTRIBUTING.md` — fork, feature branch, add tests, open PR.

## Examples

- Detect hidden data in images: `sonar analyze photo.png --mode stego --format html`
- Verify video authenticity: `sonar analyze interview.mp4 --mode deepfake --format json`
- Batch process evidence: `sonar analyze /evidence/ --output reports/ --format json`

## License

MIT. See `LICENSE` for details.

## Legal & Security

Legal notice: for legitimate forensics, research, and educational use only. Users must comply with applicable laws.

Security: report vulnerabilities per `SECURITY.md`.

---

Built by the SONAR Team — empowering digital forensics professionals with analysis tools.

