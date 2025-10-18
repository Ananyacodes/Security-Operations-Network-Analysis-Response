# Contributing to SONAR

First off, thank you for considering contributing to SONAR! It's people like you that make SONAR such a great tool for the digital forensics community.

## Code of Conduct

This project and everyone participating in it is governed by our Code of Conduct. By participating, you are expected to uphold this code.

### Our Standards

-  Be respectful and inclusive
-  Welcome newcomers and help them learn
-  Focus on what is best for the community
-  Show empathy towards other community members
-  No harassment, trolling, or derogatory comments
-  No political or inappropriate content

## How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check the existing issues to avoid duplicates.

**When submitting a bug report:**
- Use a clear and descriptive title
- Describe the exact steps to reproduce the problem
- Provide specific examples and sample files (if safe)
- Describe the behavior you observed and what you expected
- Include screenshots if applicable
- Note your environment (OS, Python version, Docker version)

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues.

**When suggesting an enhancement:**
- Use a clear and descriptive title
- Provide a detailed description of the proposed feature
- Explain why this enhancement would be useful
- List any alternative solutions you've considered

### Pull Requests

1. Fork the repo and create your branch from `main`
2. If you've added code, add tests
3. If you've changed APIs, update the documentation
4. Ensure the test suite passes
5. Make sure your code follows the style guidelines
6. Write a clear commit message

## Development Setup

```bash
# Clone your fork
git clone https://github.com/your-username/Security-Operations-Network-Analysis-Response.git
cd Security-Operations-Network-Analysis-Response/sonar

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate   # Windows

# Install dependencies
pip install -e ".[dev]"

# Install pre-commit hooks
pre-commit install

# Build Rust components
cd engine_rust
cargo build --release
cd ..
```

## Style Guidelines

### Python Code Style

We use:
- **black** for code formatting
- **isort** for import sorting
- **flake8** for linting
- **mypy** for type checking

```bash
# Format code
black core_python tests
isort core_python tests

# Check style
flake8 core_python tests
mypy core_python
```

### Rust Code Style

```bash
cd engine_rust

# Format
cargo fmt

# Lint
cargo clippy --all-targets --all-features
```

### Commit Message Guidelines

We follow [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <subject>

<body>

<footer>
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

**Examples:**
```
feat(stego): add histogram analysis for PNG files

Implements chi-square test for LSB detection in PNG images.
Includes unit tests and documentation updates.

Closes #123
```

```
fix(crypto): correct entropy calculation for small files

The previous implementation had rounding errors for files < 1KB.
Now uses higher precision float calculations.
```

## Testing Guidelines

### Running Tests

```bash
# All tests
pytest

# With coverage
pytest --cov=core_python --cov=bindings --cov-report=html

# Specific tests
pytest tests/test_stego.py
pytest -k "test_lsb"

# Rust tests
cd engine_rust
cargo test
```

### Writing Tests

- Write unit tests for new functions
- Write integration tests for new features
- Aim for >80% code coverage
- Test edge cases and error conditions
- Use descriptive test names

**Example:**
```python
def test_lsb_detection_with_hidden_data():
    """Test that LSB detection correctly identifies steganography"""
    detector = SteganographyDetector()
    result = detector.analyze("test_files/stego_image.png")
    
    assert result['confidence_score'] > 0.7
    assert "lsb_manipulation" in result['suspicious_indicators']
```

## Documentation Guidelines

### Code Documentation

- Use docstrings for all public functions/classes
- Follow Google-style docstrings
- Include examples in docstrings
- Document parameters and return values

**Example:**
```python
def analyze_steganography(file_path: str, threshold: float = 0.7) -> Dict[str, Any]:
    """
    Analyze a file for steganographic content.
    
    Performs comprehensive analysis including LSB detection, entropy analysis,
    and histogram examination to detect hidden data in files.
    
    Args:
        file_path: Path to the file to analyze
        threshold: Confidence threshold for detection (0.0-1.0)
        
    Returns:
        Dictionary containing:
            - confidence_score: Detection confidence (0.0-1.0)
            - suspicious_indicators: List of detected anomalies
            - entropy: File entropy score
            - analysis_timestamp: ISO format timestamp
            
    Example:
        >>> detector = SteganographyDetector()
        >>> result = detector.analyze("image.png", threshold=0.8)
        >>> print(f"Confidence: {result['confidence_score']:.1%}")
        Confidence: 85.3%
        
    Raises:
        FileNotFoundError: If the specified file doesn't exist
        ValueError: If threshold is not between 0.0 and 1.0
    """
```

### README and Guides

- Keep language clear and concise
- Use code examples liberally
- Add screenshots for visual features
- Update table of contents
- Test all code examples

## Project Structure

Understanding the codebase:

```
sonar/
├── core_python/          # Python implementation
│   ├── cli.py           # Entry point
│   ├── stego_detect.py  # Steganography detection
│   ├── deepfake_check.py# Deepfake detection
│   └── reporting.py     # Report generation
│
├── engine_rust/         # Rust performance layer
│   └── src/
│       ├── forensics.rs # Digital forensics
│       ├── crypto.rs    # Cryptography
│       └── dsp.rs       # Signal processing
│
├── bindings/            # Python-Rust bindings
├── tests/              # Test suite
└── docs/               # Documentation
```

## Adding New Features

### 1. New Analysis Module

**Python side (`core_python/your_module.py`):**
```python
class YourAnalyzer:
    def __init__(self):
        """Initialize analyzer"""
        pass
    
    def analyze(self, file_path: str) -> Dict[str, Any]:
        """Main analysis method"""
        pass
```

**Rust side (`engine_rust/src/your_module.rs`):**
```rust
pub struct YourAnalyzer {
    // Fields
}

impl YourAnalyzer {
    pub fn new() -> Self {
        // Constructor
    }
    
    pub fn analyze(&self, file_path: &str) -> Result<AnalysisResult> {
        // Analysis logic
    }
}
```

**Tests (`tests/test_your_module.py`):**
```python
def test_your_analyzer():
    analyzer = YourAnalyzer()
    result = analyzer.analyze("test_file.txt")
    assert result['success'] == True
```

### 2. Update Documentation

- Add to README.md
- Update QUICKSTART.md
- Add examples
- Update API documentation

### 3. Submit Pull Request

- Ensure all tests pass
- Update CHANGELOG.md
- Reference issue number
- Request review

## Community

- **GitHub Discussions**: Ask questions, share ideas
- **Issues**: Report bugs, request features  
- **Pull Requests**: Contribute code
- **Star the repo**: Show your support!

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

## Questions?

Feel free to open an issue or start a discussion. We're here to help!

---

**Thank you for contributing to SONAR! **
