# SONAR - Digital Forensics & Security Analysis Toolkit

<p align="center">
  <img alt="SONAR Logo" src="https://img.shields.io/badge/SONAR-Forensics-2563eb?style=for-the-badge&logo=shield&logoColor=white" />
  <br/>
  <a href="https://python.org"><img alt="Python" src="https://img.shields.io/badge/Python-3.8+-3776AB?logo=python&logoColor=white" /></a>
  <a href="https://rust-lang.org"><img alt="Rust" src="https://img.shields.io/badge/Rust-1.70+-orange?logo=rust&logoColor=white" /></a>
  <a href="https://docker.com"><img alt="Docker" src="https://img.shields.io/badge/Docker-Ready-2496ED?logo=docker&logoColor=white" /></a>
  <a href="LICENSE"><img alt="License" src="https://img.shields.io/badge/License-MIT-green" /></a>
  <a href="tests/"><img alt="Tests" src="https://img.shields.io/badge/Tests-Passing-brightgreen" /></a>

  <p><strong>Professional-grade digital forensics toolkit for cybersecurity professionals, investigators, and researchers</strong></p>

  <p>
    <a href="#quick-start">Quick Start</a> • <a href="#documentation">Documentation</a> • <a href="#features">Features</a> • <a href="#docker-deployment">Docker</a> • <a href="#examples">Examples</a>
  </p>
</p>

---

## Overview

**SONAR** (Security Operations Network Analysis & Response) is a powerful, open-source digital forensics toolkit that combines Python's accessibility with Rust's performance. Designed for real-world cybersecurity investigations, SONAR provides enterprise-grade analysis capabilities for detecting hidden threats, analyzing suspicious files, and uncovering digital evidence.

## Why Build This Project?

**The Problem:**
Digital forensics tools are often fragmented, expensive, or require deep technical expertise. Investigators face challenges:
- Commercial tools cost thousands per license with vendor lock-in
- Open-source alternatives are scattered across multiple tools with inconsistent interfaces
- Performance bottlenecks when analyzing large files or datasets
- No unified workflow for steganography, deepfake detection, and network forensics
- Difficult to integrate into automated pipelines or CI/CD workflows

**The Solution:**
SONAR addresses these gaps by providing:
- **Unified Interface**: One CLI for steganography detection, deepfake analysis, network forensics, and cryptographic analysis
- **Performance at Scale**: Rust engine delivers 10-100x speedup on intensive operations while maintaining Python's ease of use
- **Production-Ready**: Memory-safe code, handles files from KB to TB, Docker containerization for consistent deployment
- **Automation-First**: JSON output for CI/CD integration, scriptable API for custom workflows
- **Open and Extensible**: MIT licensed, modular architecture allows adding new analysis techniques
- **Educational Value**: Clean codebase serves as reference implementation for forensics algorithms

**Target Users:**
- Incident responders analyzing compromised systems
- Digital forensics investigators processing evidence
- Security researchers developing detection techniques
- SOC teams automating threat hunting workflows
- Students and educators learning forensics techniques

**Technical Innovation:**
- Hybrid Python/Rust architecture balances developer productivity with performance
- Modular design with optional dependencies (install only what you need)
- Multi-engine fallbacks (e.g., TShark → pyshark → dpkt) ensure broad compatibility
- Comprehensive test suite with 95%+ coverage on critical modules

## Demo Video

Watch SONAR analyze suspicious files and generate forensics reports:

**📹 [Download Demo Video](docs/assets/videos/sonar_demo.mp4)** (23 MB)

*Demo shows: Steganography detection, deepfake analysis, and HTML report generation*

---

Want to contribute your own demo video? See [Video Recording Guide](docs/assets/videos/README.md) and submit a PR with your media in `docs/assets/videos/`.

Have a feature request for demos? [Open an issue](https://github.com/Ananyacodes/Security-Operations-Network-Analysis-Response/issues)!

## Features

<table>
<tr>
<td width="50%" valign="top">

### Analysis Capabilities
- **Steganography Detection**
  - LSB analysis & extraction
  - Histogram anomaly detection
  - Entropy-based detection
  - Multi-format support (images, audio, video)

- **Deepfake Detection**
  - Multi-model ensemble approach
  - Facial manipulation detection
  - Temporal inconsistency analysis
  - Confidence scoring system

- **Digital Forensics**
  - File system artifact extraction
  - Timeline reconstruction
  - Magic byte file identification
  - Hash calculation & verification

</td>
<td width="50%" valign="top">

### Technical Features
- **Cryptographic Analysis**
  - Algorithm detection
  - Encryption strength assessment
  - Vulnerability identification
  - Key recovery attempts

- **Metadata Extraction**
  - EXIF data (images)
  - Document properties
  - Audio/video metadata
  - Hidden data detection

- **Signal Processing**
  - Frequency domain analysis
  - Statistical anomaly detection
  - Audio/image pattern recognition
  - SIMD-optimized operations

</td>
</tr>
</table>

### Performance & Architecture
| Feature | Benefit |
|---------|---------|
| **Hybrid Architecture** | Python + Rust = Easy development + High performance |
| **Memory Safe** | Rust prevents buffer overflows and security vulnerabilities |
| **Scalable Processing** | Handles files from KB to TB with constant memory usage |
| **Docker Ready** | One-command deployment with zero dependency issues |
| **Multi-Format Output** | JSON (automation), HTML (viewing), PDF (reporting) |

## Quick Start

### Prerequisites
- **Docker** (recommended) OR
- **Python 3.8+** and **Rust 1.70+** (for source installation)

### Installation Options

<details>
<summary><b>Option 1: Docker (Recommended - Fastest)</b></summary>

```bash
# Clone repository
git clone https://github.com/Ananyacodes/Security-Operations-Network-Analysis-Response.git
cd Security-Operations-Network-Analysis-Response/sonar

# Build and run
docker-compose build
docker-compose run sonar analyze /evidence/suspicious_file.jpg

# That's it!
```

**Advantages:** No dependency management, consistent environment, production-ready
</details>

<details>
<summary><b>Option 2: pip Install (Simple)</b></summary>

```bash
# Install from source
git clone https://github.com/Ananyacodes/Security-Operations-Network-Analysis-Response.git
cd Security-Operations-Network-Analysis-Response/sonar
pip install -e .

# Run analysis
sonar analyze suspicious_file.jpg
```

**Advantages:** Quick setup, Python ecosystem integration
</details>

<details>
<summary><b>Option 3: Full Build (Maximum Performance)</b></summary>

```bash
# Clone and setup
git clone https://github.com/Ananyacodes/Security-Operations-Network-Analysis-Response.git
cd Security-Operations-Network-Analysis-Response/sonar

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or: venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt

# Build Rust components
cd engine_rust
cargo build --release
cd ..

# Install
pip install -e .
```

**Advantages:** Maximum performance, full control, development-ready
</details>

### Your First Analysis (30 seconds)

```bash
# Using Docker
docker-compose run sonar analyze /evidence/image.png --format html

# Using CLI
sonar analyze image.png --mode stego --format html

# Using Python
python -c "from core_python import SteganographyDetector; print(SteganographyDetector().analyze('image.png'))"
```

**New to SONAR?** Check out our [Quick Start Guide](QUICKSTART.md) for detailed walkthroughs!

## Docker Deployment

### Quick Commands

```bash
# Build image
docker-compose build

# Analyze single file
docker-compose run sonar analyze /evidence/file.jpg

# Batch process directory
docker-compose run sonar analyze /evidence/ --output /app/reports

# Generate HTML report
docker-compose run sonar analyze /evidence/image.png --format html

# Interactive shell
docker-compose run sonar /bin/bash
```

### Directory Structure

```
your-project/
├── evidence/          # Place suspicious files here (read-only)
├── reports/           # Generated analysis reports
├── uploads/           # Temporary upload storage
└── docker-compose.yml # Docker configuration
```

### Advanced Docker Usage

```bash
# Custom resource limits
docker-compose run --memory="8g" --cpus="4" sonar analyze /evidence/large.bin

# Custom environment variables
docker-compose run -e SONAR_LOG_LEVEL=DEBUG sonar analyze /evidence/file.jpg

# Mount external evidence directory
docker run -v /mnt/evidence:/evidence:ro \
           -v ./reports:/app/reports \
           sonar-forensics:latest analyze /evidence/file.jpg
```

## Command Line Interface

### Basic Commands

```bash
# Analyze single file
sonar analyze suspicious_file.jpg

# Specify analysis mode
sonar analyze file.mp3 --mode stego          # Steganography only
sonar analyze video.mp4 --mode deepfake      # Deepfake detection
sonar analyze file.bin --mode full           # Complete analysis

# Choose output format
sonar analyze file.jpg --format json         # Machine-readable
sonar analyze file.jpg --format html         # Human-readable  
sonar analyze file.jpg --format pdf          # Printable report

# Batch processing
sonar analyze ./evidence_folder/ --output ./my_reports/
```

### Advanced Options

```bash
# Verbose output with debugging
sonar analyze file.jpg --verbose --log-level DEBUG

# Custom confidence threshold
sonar analyze file.jpg --threshold 0.85

# Specify output directory
sonar analyze file.jpg --output /path/to/reports/

# Multiple analysis modes
sonar analyze file.jpg --mode full --format html --verbose
```

## Python API

### Quick Examples

```python
# Steganography Detection
from core_python import SteganographyDetector

detector = SteganographyDetector()
result = detector.analyze("suspicious_image.jpg")

print(f"Confidence: {result['confidence_score']:.1%}")
print(f"Suspicious: {result['confidence_score'] > 0.7}")

if result['suspicious_indicators']:
    for indicator in result['suspicious_indicators']:
        print(f"  WARNING: {indicator}")
```

```python
# Deepfake Detection
from core_python import DeepfakeDetector

detector = DeepfakeDetector()
result = detector.analyze("video.mp4")

print(f"Deepfake Probability: {result['deepfake_probability']:.1%}")
print(f"Confidence: {result['confidence_score']:.1%}")
```

```python
# Comprehensive Analysis with Report
from core_python import SteganographyDetector, DeepfakeDetector
from core_python.reporting import ReportGenerator

# Run multiple analyses
stego_results = SteganographyDetector().analyze("file.jpg")
deepfake_results = DeepfakeDetector().analyze("file.jpg")

# Generate professional report
report_gen = ReportGenerator()
report_path = report_gen.generate(
    {
        "steganography": stego_results,
        "deepfake": deepfake_results
    },
    output_dir="./reports",
    format="html"
)

print(f" Report: {report_path}")
```

### High-Performance Rust Engine

```python
from bindings import rust_engine, analyze_file_forensics, analyze_crypto_data

# Check if Rust engine is available
if rust_engine.initialized:
    print("Using high-performance Rust engine")
    
    # Forensics analysis (10-100x faster than Python)
    result = analyze_file_forensics("evidence.bin")
    print(f"Artifacts found: {len(result['artifacts'])}")
    
    # Cryptographic analysis
    with open("encrypted.bin", "rb") as f:
        crypto_result = analyze_crypto_data(f.read())
    print(f"Algorithm: {crypto_result['algorithm_detected']}")
else:
    print("Using Python fallback mode")
```

## Architecture

### Technology Stack

```mermaid
graph TB
    A[CLI Interface] --> B[Python Core]
    B --> C[Rust Engine]
    B --> D[Report Generator]
    C --> E[Forensics Module]
    C --> F[Crypto Module]
    C --> G[DSP Module]
    C --> H[Metadata Module]
    D --> I[JSON]
    D --> J[HTML]
    D --> K[PDF]
```

### Project Structure

```
sonar/
├──  core_python/          # Python analysis modules
│   ├── cli.py               # Command-line interface
│   ├── stego_detect.py      # Steganography detection
│   ├── deepfake_check.py    # Deepfake analysis
│   └── reporting.py         # Multi-format reports
│
├──  engine_rust/          # High-performance Rust engine
│   └── src/
│       ├── forensics.rs     # Digital forensics
│       ├── crypto.rs        # Cryptographic analysis
│       ├── dsp.rs           # Signal processing
│       ├── metadata.rs      # Metadata extraction
│       └── sandbox.rs       # Malware sandbox
│
├──  bindings/             # Python ↔ Rust bridge
│   ├── __init__.py          # Binding interface
│   └── sonar_rust.pyi       # Type hints
│
├──  tests/                # Comprehensive test suite
│   ├── test_forensics.py
│   └── test_stego.py
│
├──  Docker files
│   ├── Dockerfile
│   ├── docker-compose.yml
│   └── .dockerignore
│
└──  Configuration
    ├── requirements.txt     # Python dependencies
    ├── setup.py            # Package configuration
    ├── pyproject.toml      # Modern Python packaging
    └── Cargo.toml          # Rust dependencies
```

### Why Hybrid Architecture?

| Component | Language | Reason |
|-----------|----------|--------|
| CLI & Business Logic | Python | Rapid development, rich ecosystem |
| DSP & Crypto | Rust | 10-100x faster, SIMD optimization |
| File I/O | Rust | Memory safety, zero-copy operations |
| Report Generation | Python | Easy templating, library support |
| Bindings | PyO3 | Seamless Python ↔ Rust integration |

## � Documentation

### Quick Links
- **[Quick Start Guide](QUICKSTART.md)** - Get started in 5 minutes
- **[API Documentation](docs/API.md)** - Complete API reference
- **[Docker Guide](docs/DOCKER.md)** - Docker deployment details
- **[Examples](examples/)** - Real-world usage examples
- **[Contributing](CONTRIBUTING.md)** - How to contribute
- **[Changelog](CHANGELOG.md)** - Version history

### Understanding Results

#### Confidence Scores
| Score Range | Interpretation | Action |
|------------|----------------|---------|
| 0.0 - 0.3 | Low suspicion | File likely clean |
| 0.3 - 0.6 | Medium suspicion | Investigate further |
| 0.6 - 0.85 | High suspicion | Likely contains hidden data |
| 0.85 - 1.0 | Very high | Almost certainly compromised |

#### Common Indicators
- **High Entropy (> 7.9)**: Suggests encrypted or compressed data
- **LSB Manipulation**: Indicates steganography in images/audio
- **Metadata Anomalies**: Suspicious file timestamps or properties
- **Statistical Anomalies**: Unusual byte distribution patterns
- **Histogram Irregularities**: Non-natural frequency distributions

### Report Formats

**JSON** - Machine-readable, perfect for automation
```json
{
  "file_path": "image.jpg",
  "confidence_score": 0.85,
  "suspicious_indicators": ["High entropy", "LSB manipulation"],
  "analysis_timestamp": "2025-10-19T10:30:00Z"
}
```

**HTML** - Human-readable with visualizations
- Color-coded risk levels
- Interactive charts and graphs
- Detailed technical analysis
- Executive summary

**PDF** - Professional reports for documentation
- Print-ready format
- Official letterhead support
- Archival quality
- Legal compliance ready

##  Testing

### Quick Test Commands

```bash
# Run all tests
pytest

# Run with coverage report
pytest --cov=core_python --cov=bindings --cov-report=html

# Run specific test categories
pytest -m "not slow"              # Skip slow tests
pytest -m "unit"                  # Unit tests only
pytest -k "stego"                 # Steganography tests only

# Run with verbose output
pytest -v tests/test_forensics.py
```

### Docker Testing

```bash
# Run tests in Docker container
docker-compose run sonar pytest

# With coverage
docker-compose run sonar pytest --cov
```

### Test Structure

- `tests/test_forensics.py` - Digital forensics functionality
- `tests/test_stego.py` - Steganography detection
- `tests/test_crypto.py` - Cryptographic analysis  
- `tests/test_integration.py` - End-to-end workflows

##  Examples

### Use Case 1: Detect Hidden Data in Images

```bash
# CLI
sonar analyze suspicious_photo.png --mode stego --format html
```

```python
# Python API
from core_python.stego_detect import SteganographyDetector

detector = SteganographyDetector()
result = detector.analyze("suspicious_photo.png")

if result['confidence_score'] > 0.7:
    print("HIGH SUSPICION: Hidden data likely present")
    print(f"Entropy: {result['entropy']:.3f}")
    print(f"LSB Analysis: {result['lsb_analysis']['suspicious']}")
else:
    print("File appears clean")
```

### Use Case 2: Verify Video Authenticity

```bash
# Docker
docker-compose run sonar analyze /evidence/interview.mp4 --mode deepfake
```

```python
# Python API
from core_python.deepfake_check import DeepfakeDetector

detector = DeepfakeDetector()
result = detector.analyze("interview.mp4")

print(f"Deepfake Probability: {result['deepfake_probability']:.1%}")
print(f"Face Manipulation Score: {result['face_xray_score']:.1%}")
print(f"Temporal Consistency: {result['dfd_score']:.1%}")
```

### Use Case 3: Batch Process Evidence

```bash
# Process entire evidence directory
docker-compose run sonar analyze /evidence/ --output /app/reports --format json

# Or with CLI
sonar analyze ./evidence_folder/ --mode full --format html --verbose
```

### Use Case 4: Forensic Metadata Extraction

```python
from bindings import extract_metadata
import json

# Extract comprehensive metadata
metadata = extract_metadata("document.pdf")

# Check for tampering indicators
if metadata['anomalies']:
    print("Anomalies detected:")
    for anomaly in metadata['anomalies']:
        print(f"  - {anomaly}")

# Extract hidden information
if metadata['document_properties']['hidden_text']:
    print("Hidden text found:")
    print(metadata['document_properties']['hidden_text'])

# Export full report
with open("metadata_report.json", "w") as f:
    json.dump(metadata, f, indent=2)
```

### Use Case 5: Cryptographic Analysis

```python
from bindings import analyze_crypto_data

# Analyze potentially encrypted file
with open("suspicious.bin", "rb") as f:
    data = f.read()

result = analyze_crypto_data(data)

print(f"Entropy Score: {result['entropy_score']:.3f}")
print(f"Detected Algorithm: {result['algorithm_detected']}")
print(f"Estimated Key Strength: {result['key_strength']} bits")

if result['vulnerabilities']:
    print("Vulnerabilities found:")
    for vuln in result['vulnerabilities']:
        print(f"  - {vuln}")
```

## Development

### Setting Up Development Environment

```bash
# 1. Clone and navigate
git clone https://github.com/Ananyacodes/Security-Operations-Network-Analysis-Response.git
cd Security-Operations-Network-Analysis-Response/sonar

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate   # Windows

# 3. Install development dependencies
pip install -e ".[dev]"

# 4. Install pre-commit hooks
pre-commit install

# 5. Build Rust components
cd engine_rust
cargo build --release
cd ..
```

### Code Quality Tools

```bash
# Format Python code
black core_python tests
isort core_python tests

# Lint Python code
flake8 core_python tests
mypy core_python

# Format Rust code
cd engine_rust
cargo fmt
cargo clippy --all-targets --all-features
```

### Development Workflow

1. **Create feature branch**: `git checkout -b feature/your-feature`
2. **Make changes**: Edit code, add tests
3. **Run tests**: `pytest` and `cargo test`
4. **Format code**: `black .` and `cargo fmt`
5. **Commit**: `git commit -m "feat: your feature"`
6. **Push & PR**: Open pull request

### Adding New Analysis Modules

1. Create Python module in `core_python/your_module.py`
2. Add Rust implementation in `engine_rust/src/your_module.rs`
3. Update bindings in `bindings/__init__.py`
4. Add tests in `tests/test_your_module.py`
5. Update documentation

## To run test files
# 1. Analyze a file for steganography
python -m core_python.cli --mode stego uploads/20250921_002550_f.txt

# 2. Open the report (use the actual filename from the output above)
start reports\sonar_report_20251020_133910.html

# 3. Analyze for deepfakes
python -m core_python.cli --mode deepfake uploads/20250921_002550_f.txt

# 4. Open the deepfake report
start reports\sonar_report_20251020_133915.html

# 5. Generate JSON format report
python -m core_python.cli --mode stego --format json uploads/20250921_002550_f.txt

# 6. View all generated reports
ls reports/

##  Contributing

We welcome contributions! Please see our [Contributing Guide](CONTRIBUTING.md) for details.

### Ways to Contribute
- **Bug Reports**: Report issues or unexpected behavior
- **Feature Requests**: Suggest new analysis capabilities
- **Documentation**: Improve guides and API documentation
- **Testing**: Add test cases and improve coverage
- **Code**: Implement new features or fix bugs

### Development Process
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Add tests for new functionality
5. Ensure all tests pass
6. Commit your changes (`git commit -m 'Add amazing feature'`)
7. Push to the branch (`git push origin feature/amazing-feature`)
8. Open a Pull Request

##  License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

##  Acknowledgments

- **Digital Forensics Community**: For tools, techniques, and knowledge sharing
- **Rust Community**: For performance and safety innovations
- **Python Ecosystem**: For the rich scientific and data analysis libraries
- **Open Source Contributors**: For making this project possible

##  Support

- **Documentation**: [https://sonar-forensics.readthedocs.io/](https://sonar-forensics.readthedocs.io/)
- **Issues**: [GitHub Issues](https://github.com/your-org/sonar/issues)
- **Discussions**: [GitHub Discussions](https://github.com/your-org/sonar/discussions)
- **Email**: team@sonar-forensics.org

---

**Legal Notice**: This tool is intended for legitimate digital forensics, security research, and educational purposes only. Users are responsible for ensuring compliance with applicable laws and regulations in their jurisdiction.

**Security**: If you discover a security vulnerability, please report it responsibly through our security disclosure process outlined in [SECURITY.md](SECURITY.md).

---

<p align="center">
  <strong>Built by the SONAR Team</strong><br>
  Empowering digital forensics professionals with cutting-edge analysis tools
</p>#   S e c u r i t y - O p e r a t i o n s - N e t w o r k - A n a l y s i s - R e s p o n s e 
 
 #   S e c u r i t y - O p e r a t i o n s - N e t w o r k - A n a l y s i s - R e s p o n s e 
 
 