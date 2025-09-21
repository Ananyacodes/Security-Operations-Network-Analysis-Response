# SONAR - Digital Forensics and Security Analysis Toolkit

![SONAR Logo](https://img.shields.io/badge/SONAR-Forensics-blue?style=for-the-badge)
[![Python](https://img.shields.io/badge/Python-3.8+-blue?logo=python&logoColor=white)](https://python.org)
[![Rust](https://img.shields.io/badge/Rust-1.70+-orange?logo=rust&logoColor=white)](https://rust-lang.org)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)
[![Tests](https://img.shields.io/badge/Tests-Passing-brightgreen)](tests/)

**SONAR** (Security Operations Network Analysis & Response) is an advanced, open-source digital forensics and security analysis toolkit that combines the ease of Python with the performance of Rust. It provides comprehensive capabilities for digital investigations, steganography detection, cryptographic analysis, and malware sandbox testing.

## 🚀 Features

### Core Analysis Capabilities
- **🔍 Digital Forensics**: File system analysis, artifact extraction, timeline generation
- **🕵️ Steganography Detection**: Advanced LSB analysis, histogram detection, statistical analysis
- **🔐 Cryptographic Analysis**: Hash analysis, encryption detection, key strength assessment  
- **📊 Metadata Extraction**: EXIF data, document properties, audio/video metadata
- **🎵 Signal Processing**: Audio analysis, image processing, frequency domain analysis
- **🧪 Sandbox Analysis**: Dynamic malware analysis in isolated environments

### Performance & Architecture
- **⚡ Hybrid Architecture**: Python for ease of use, Rust for performance-critical operations
- **🔄 Modular Design**: Pluggable analysis modules and extensible framework
- **📈 Scalable**: Efficient processing of large datasets and files
- **🛡️ Safe**: Memory-safe Rust core with secure Python bindings

### Output & Reporting
- **📋 Multiple Formats**: JSON, HTML, PDF report generation
- **📊 Rich Visualizations**: Charts, graphs, and interactive reports
- **🔗 Integration Ready**: API-friendly output for automation and integration

## 📋 Quick Start

### Prerequisites
- Python 3.8 or higher
- Rust 1.70 or higher (for building from source)
- Git

### Installation

#### Option 1: Install from PyPI (Recommended)
```bash
pip install sonar-forensics
```

#### Option 2: Install with All Features
```bash
pip install sonar-forensics[all]
```

#### Option 3: Build from Source
```bash
git clone https://github.com/your-org/sonar.git
cd sonar
pip install -e .

# Build Rust components
cd engine_rust
cargo build --release
cd ..
```

### Basic Usage

#### Command Line Interface
```bash
# Analyze a single file
sonar analyze /path/to/suspicious/file.jpg

# Analyze with specific mode
sonar analyze /path/to/file.mp3 --mode stego --format json

# Analyze entire directory
sonar analyze /evidence/directory --output ./reports

# Generate detailed HTML report
sonar analyze image.png --format html --verbose
```

#### Python API
```python
from core_python import SteganographyDetector, DeepfakeDetector
from core_python.reporting import ReportGenerator

# Initialize detectors
stego_detector = SteganographyDetector()
deepfake_detector = DeepfakeDetector()

# Analyze for steganography
stego_results = stego_detector.analyze("suspicious_image.jpg")
print(f"Confidence: {stego_results['confidence_score']:.2%}")

# Analyze for deepfakes
deepfake_results = deepfake_detector.analyze("video.mp4")
print(f"Deepfake probability: {deepfake_results['deepfake_probability']:.2%}")

# Generate comprehensive report
report_gen = ReportGenerator()
report_path = report_gen.generate(
    {"steganography": stego_results, "deepfake": deepfake_results},
    output_dir="./reports",
    format="html"
)
print(f"Report saved: {report_path}")
```

#### Rust Engine (High Performance)
```python
from bindings import analyze_file_forensics, rust_engine

# Check if Rust engine is available
if rust_engine.initialized:
    # Use high-performance Rust analysis
    result = analyze_file_forensics("/path/to/evidence.bin")
    print(f"Artifacts found: {len(result['artifacts'])}")
else:
    print("Using Python fallback mode")
```

## 🏗️ Project Structure

```
sonar/
├── core_python/           # Python core modules
│   ├── __init__.py       # Main package exports
│   ├── cli.py            # Command-line interface
│   ├── stego_detect.py   # Steganography detection
│   ├── deepfake_check.py # Deepfake detection
│   └── reporting.py      # Report generation
├── engine_rust/          # High-performance Rust engine
│   ├── src/
│   │   ├── lib.rs        # Main library interface
│   │   ├── forensics.rs  # Digital forensics analysis
│   │   ├── crypto.rs     # Cryptographic analysis
│   │   ├── metadata.rs   # Metadata extraction
│   │   ├── dsp.rs        # Digital signal processing
│   │   └── sandbox.rs    # Sandbox analysis
│   └── Cargo.toml        # Rust dependencies
├── bindings/             # Python-Rust bindings
│   ├── __init__.py       # Binding interface
│   └── sonar_rust.pyi    # Type hints
├── tests/                # Test suites
│   ├── test_forensics.py # Forensics tests
│   └── test_stego.py     # Steganography tests
├── reports/              # Generated reports
├── requirements.txt      # Python dependencies
├── setup.py             # Package setup
├── pyproject.toml       # Modern Python packaging
└── README.md            # This file
```

## 🔧 Configuration

### Environment Variables
```bash
export SONAR_RUST_ENGINE=1          # Enable Rust engine (default: auto-detect)
export SONAR_LOG_LEVEL=INFO         # Logging level
export SONAR_CACHE_DIR=~/.sonar     # Cache directory
export SONAR_MAX_FILE_SIZE=100MB    # Maximum file size for analysis
```

### Configuration File (sonar.yaml)
```yaml
analysis:
  max_file_size: "100MB"
  timeout_seconds: 300
  enable_rust_engine: true

steganography:
  detect_lsb: true
  analyze_histograms: true
  check_entropy: true

deepfake:
  models:
    - "face_x_ray"
    - "capsule_forensics"
  confidence_threshold: 0.7

reporting:
  default_format: "html"
  include_thumbnails: true
  detailed_analysis: true
```

## 🧪 Testing

### Run All Tests
```bash
# Run full test suite
pytest

# Run with coverage
pytest --cov=core_python --cov=bindings

# Run specific test categories
pytest -m "not slow"           # Skip slow tests
pytest -m "unit"               # Unit tests only
pytest -m "integration"        # Integration tests only
```

### Run Individual Test Modules
```bash
# Test forensics functionality
python tests/test_forensics.py

# Test steganography detection
python tests/test_stego.py

# Test with verbose output
python tests/test_forensics.py -v
```

## 📊 Examples

### Steganography Detection
```python
from core_python.stego_detect import SteganographyDetector
from pathlib import Path

detector = SteganographyDetector()

# Analyze suspicious image
result = detector.analyze(Path("suspicious_image.png"))

print(f"File: {result['file_path']}")
print(f"Type: {result['file_type']}")
print(f"Confidence: {result['confidence_score']:.1%}")

if result['suspicious_indicators']:
    print("Suspicious indicators found:")
    for indicator in result['suspicious_indicators']:
        print(f"  • {indicator}")
```

### Cryptographic Analysis
```python
from bindings import analyze_crypto_data

# Analyze encrypted file
with open("encrypted_file.bin", "rb") as f:
    data = f.read()

crypto_result = analyze_crypto_data(data)

print(f"Algorithm detected: {crypto_result['algorithm_detected']}")
print(f"Entropy score: {crypto_result['entropy_score']:.3f}")
print(f"Key strength: {crypto_result['key_strength']} bits")

if crypto_result['vulnerabilities']:
    print("Vulnerabilities found:")
    for vuln in crypto_result['vulnerabilities']:
        print(f"  ⚠️  {vuln}")
```

### Batch Processing
```python
from core_python.cli import main
from pathlib import Path
import sys

# Process entire evidence directory
evidence_dir = Path("/evidence/case_2023_001")
output_dir = Path("./analysis_results")

# Set CLI arguments programmatically
sys.argv = [
    "sonar",
    str(evidence_dir),
    "--output", str(output_dir),
    "--mode", "full",
    "--format", "json",
    "--verbose"
]

# Run analysis
main()
```

## 🛠️ Development

### Setting Up Development Environment
```bash
# Clone repository
git clone https://github.com/your-org/sonar.git
cd sonar

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate     # Windows

# Install in development mode
pip install -e .[dev]

# Install pre-commit hooks
pre-commit install

# Build Rust components
cd engine_rust
cargo build --release
```

### Code Style
```bash
# Format Python code
black .
isort .

# Check code style
flake8
mypy .

# Format Rust code
cd engine_rust
cargo fmt
cargo clippy
```

### Adding New Analysis Modules
1. Create new module in `core_python/`
2. Add corresponding Rust implementation in `engine_rust/src/`
3. Update bindings in `bindings/`
4. Add tests in `tests/`
5. Update documentation

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guide](CONTRIBUTING.md) for details.

### Ways to Contribute
- 🐛 **Bug Reports**: Report issues or unexpected behavior
- ✨ **Feature Requests**: Suggest new analysis capabilities
- 📝 **Documentation**: Improve guides and API documentation
- 🧪 **Testing**: Add test cases and improve coverage
- 🔧 **Code**: Implement new features or fix bugs

### Development Process
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Add tests for new functionality
5. Ensure all tests pass
6. Commit your changes (`git commit -m 'Add amazing feature'`)
7. Push to the branch (`git push origin feature/amazing-feature`)
8. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Digital Forensics Community**: For tools, techniques, and knowledge sharing
- **Rust Community**: For performance and safety innovations
- **Python Ecosystem**: For the rich scientific and data analysis libraries
- **Open Source Contributors**: For making this project possible

## 📞 Support

- **Documentation**: [https://sonar-forensics.readthedocs.io/](https://sonar-forensics.readthedocs.io/)
- **Issues**: [GitHub Issues](https://github.com/your-org/sonar/issues)
- **Discussions**: [GitHub Discussions](https://github.com/your-org/sonar/discussions)
- **Email**: team@sonar-forensics.org

---

**⚠️ Legal Notice**: This tool is intended for legitimate digital forensics, security research, and educational purposes only. Users are responsible for ensuring compliance with applicable laws and regulations in their jurisdiction.

**🔒 Security**: If you discover a security vulnerability, please report it responsibly through our security disclosure process outlined in [SECURITY.md](SECURITY.md).

---

<p align="center">
  <strong>Built with ❤️ by the SONAR Team</strong><br>
  Empowering digital forensics professionals with cutting-edge analysis tools
</p>#   S e c u r i t y - O p e r a t i o n s - N e t w o r k - A n a l y s i s - R e s p o n s e  
 #   S e c u r i t y - O p e r a t i o n s - N e t w o r k - A n a l y s i s - R e s p o n s e  
 