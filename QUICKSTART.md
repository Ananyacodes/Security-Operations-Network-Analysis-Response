# SONAR Quick Start Guide

Get started with SONAR in under 5 minutes!

## Table of Contents
- [Installation Methods](#installation-methods)
- [First Analysis](#first-analysis)
- [Common Use Cases](#common-use-cases)
- [Docker Quick Start](#docker-quick-start)
- [Troubleshooting](#troubleshooting)

---

## Installation Methods

### Method 1: Docker (Recommended)
- [Wireshark Setup (Windows)](#wireshark-setup-windows)
**Fastest and most reliable method - no dependency hassles!**

```bash
# Clone the repository
cd Security-Operations-Network-Analysis-Response/sonar

# Build the Docker image
docker-compose build

# Verify installation
docker-compose run sonar --version
```

**Done!** Skip to [First Analysis](#first-analysis) below.

---

### Method 2: pip Install (Simple)
**Good for Python developers**

```bash
# Install from PyPI (when published)
pip install sonar-forensics

# Or install from source
git clone https://github.com/Ananyacodes/Security-Operations-Network-Analysis-Response.git
cd Security-Operations-Network-Analysis-Response/sonar
pip install -e .
```

---

---

## Wireshark Setup (Windows)

Network forensics features use Wireshark’s TShark when available (best results), with a pure-Python fallback.

1) Install Wireshark and TShark

- Download the official installer from: https://www.wireshark.org/download.html
- During setup, ensure “TShark” is selected and allow the installer to add Wireshark to PATH.
- After installation, open a new PowerShell and verify:

```powershell

### Method 3: From Source (Full Control)
**For developers who want to modify the code**
```

2) Optional Python packages (fallbacks)

- If TShark is not available, SONAR will try dpkt.
- Install extras for network features:

```powershell

```bash

# 1. Clone repository
git clone https://github.com/Ananyacodes/Security-Operations-Network-Analysis-Response.git
```

3) Analyze PCAP files

```powershell
cd Security-Operations-Network-Analysis-Response/sonar

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
```

Tips:
- pyshark requires TShark. If pyshark isn’t installed or TShark is missing, SONAR falls back automatically.
- The HTML report will include a Network Forensics section with flows, DNS, HTTP, and indicators.
# or
venv\Scripts\activate     # Windows

# 3. Install Python dependencies
pip install -r requirements.txt

# 4. Build Rust components (optional, for performance)
cd engine_rust
cargo build --release
cd ..

# 5. Install in development mode
pip install -e .
```

---

## First Analysis

### Using Docker
```bash
# Place your suspicious file in ./evidence/ directory
mkdir -p evidence
cp /path/to/suspicious_file.jpg evidence/

# Run analysis
docker-compose run sonar analyze /evidence/suspicious_file.jpg

# Check results
ls -lh reports/
```

### Using Python CLI
```bash
# Analyze a file
sonar analyze suspicious_file.jpg

# Analyze with specific mode
sonar analyze image.png --mode stego --format html

# Analyze entire directory
sonar analyze ./evidence/ --output ./my-reports
```

### Using Python API
```python
from core_python import SteganographyDetector, DeepfakeDetector

# Quick steganography check
detector = SteganographyDetector()
result = detector.analyze("image.png")
print(f"Suspicious: {result['confidence_score'] > 0.7}")
print(f"Confidence: {result['confidence_score']:.1%}")
```

---

## Common Use Cases

### 1. Detect Hidden Data in Images
```bash
# CLI
sonar analyze suspicious_image.png --mode stego --format html

# Python
from core_python.stego_detect import SteganographyDetector
detector = SteganographyDetector()
result = detector.analyze("suspicious_image.png")
```

### 2. Verify Video Authenticity
```bash
# CLI
sonar analyze video.mp4 --mode deepfake --format json

# Python
from core_python.deepfake_check import DeepfakeDetector
detector = DeepfakeDetector()
result = detector.analyze("video.mp4")
```

### 3. Batch Process Evidence Files
```bash
# Docker
docker-compose run sonar analyze /evidence/ --output /app/reports

# CLI
sonar analyze ./evidence_folder/ --mode full --format json
```

### 4. Extract Metadata from Files
```python
from bindings import extract_metadata

metadata = extract_metadata("document.pdf")
print(f"Author: {metadata['document_properties']['author']}")
print(f"Created: {metadata['basic_metadata']['created']}")
```

### 5. Analyze Encrypted Files
```python
from bindings import analyze_crypto_data

with open("encrypted_file.bin", "rb") as f:
    data = f.read()

result = analyze_crypto_data(data)
print(f"Algorithm: {result['algorithm_detected']}")
print(f"Entropy: {result['entropy_score']:.3f}")
```

---

## Docker Quick Start

### Basic Commands
```bash
# Build image
docker-compose build

# Run analysis
docker-compose run sonar analyze /evidence/file.jpg

# Interactive shell
docker-compose run sonar /bin/bash

# View logs
docker-compose logs -f sonar
```

### Advanced Usage
```bash
# Custom resource limits
docker-compose run --memory="4g" --cpus="2" sonar analyze /evidence/large_file.bin

# Mount custom evidence directory
docker run -v /path/to/evidence:/evidence:ro \
           -v ./reports:/app/reports \
           sonar-forensics:latest analyze /evidence/file.jpg

# Run with custom environment variables
docker-compose run -e SONAR_LOG_LEVEL=DEBUG sonar analyze /evidence/file.jpg
```

---

## Environment Variables

```bash
# Enable/disable Rust engine
export SONAR_RUST_ENGINE=1          # 1=enable, 0=disable

# Set logging level
export SONAR_LOG_LEVEL=INFO         # DEBUG, INFO, WARNING, ERROR

# Set cache directory
export SONAR_CACHE_DIR=~/.sonar

# Maximum file size for analysis
export SONAR_MAX_FILE_SIZE=500MB
```

---

## Output Formats

### JSON (Machine-readable)
```bash
sonar analyze file.jpg --format json
```
**Best for:** Automation, integration with other tools, parsing

### HTML (Human-readable)
```bash
sonar analyze file.jpg --format html
```
**Best for:** Viewing in browser, sharing with team, presentations

### PDF (Printable)
```bash
sonar analyze file.jpg --format pdf
```
**Best for:** Reports, documentation, archiving

---

## Understanding Results

### Confidence Scores
- **0.0 - 0.3**: Low suspicion (likely clean)
- **0.3 - 0.6**: Medium suspicion (investigate further)
- **0.6 - 0.85**: High suspicion (likely contains hidden data)
- **0.85 - 1.0**: Very high suspicion (almost certainly compromised)

### Common Indicators
- **High Entropy**: Suggests encrypted or compressed data
- **LSB Manipulation**: Indicates steganography in images
- **Metadata Anomalies**: Suspicious file properties
- **Statistical Anomalies**: Unusual data patterns

---

## Troubleshooting

### Issue: "File not found"
```bash
# Check file path is correct
ls -lh /path/to/file

# Use absolute paths
sonar analyze /absolute/path/to/file.jpg
```

### Issue: "Permission denied"
```bash
# Check file permissions
chmod 644 file.jpg

# Run with appropriate user (Docker)
docker-compose run --user $(id -u):$(id -g) sonar analyze /evidence/file.jpg
```

### Issue: "Rust engine not available"
```bash
# Check if Rust is built
cd engine_rust && cargo build --release

# Use Python fallback
export SONAR_RUST_ENGINE=0
sonar analyze file.jpg
```

### Issue: "Out of memory"
```bash
# Increase Docker memory limit
docker-compose run --memory="8g" sonar analyze large_file.bin

# Or use chunk processing for very large files
```

### Enable Debug Logging
```bash
# Set debug level
export SONAR_LOG_LEVEL=DEBUG
sonar analyze file.jpg

# Or in Docker
docker-compose run -e SONAR_LOG_LEVEL=DEBUG sonar analyze /evidence/file.jpg
```

---

## Next Steps

- 📖 Read the full [README](README.md) for detailed documentation
- 🧪 Check the [examples directory](examples/) for code samples
- 🐛 Report issues on [GitHub Issues](https://github.com/Ananyacodes/Security-Operations-Network-Analysis-Response/issues)
- 💬 Join discussions on [GitHub Discussions](https://github.com/Ananyacodes/Security-Operations-Network-Analysis-Response/discussions)

---

## Quick Reference Card

```bash
# Most common commands
sonar analyze file.jpg                           # Basic analysis
sonar analyze file.jpg --mode stego              # Steganography only
sonar analyze file.jpg --format html             # HTML report
sonar analyze folder/ --output ./reports         # Batch processing
docker-compose run sonar analyze /evidence/file  # Docker analysis

# Get help
sonar --help
sonar analyze --help
docker-compose run sonar --help
```

---

**Need help?** Check our [documentation](https://github.com/Ananyacodes/Security-Operations-Network-Analysis-Response) or open an issue!
