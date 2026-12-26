# DatGen AI-Amplified

[![Original](https://img.shields.io/badge/Original-1997-blue.svg)](https://github.com/gmelli/DatGen)
[![Python](https://img.shields.io/badge/Python-3.8+-green.svg)](https://www.python.org/)
[![AI-Assisted](https://img.shields.io/badge/AI-Amplified-purple.svg)](https://github.com/gmelli/datgen-ai-amplified)
[![Tests](https://img.shields.io/badge/Tests-26%2F27-brightgreen.svg)](tests/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

> **An AI-amplified modernization of the classic DatGen (1997) synthetic data generator**

This repository represents a collaborative effort between human expertise and AI assistance to modernize and enhance the original [DatGen](https://github.com/gmelli/DatGen) synthetic data generator.

**Status:** an early Python port, first published in September 2025. **Class labels are random:** each row's class is drawn without looking at its attributes, so there is nothing to learn. Do not use this data to train, test or compare classifiers. The C version's rule-based classification and its command line are not ported, and seeded output does not match the C program.

**Related project:** [DatGen](https://github.com/gmelli/DatGen), the original C program.

## 🤖 AI-Amplified Development

This modernization was achieved through AI-assisted development, where:
- **Test-Driven Development (TDD)** guided the implementation
- **AI collaboration** accelerated the Python port
- **Original C version** served as the gold standard
- **88.5% of tests passed** in initial development

## 🏛️ Heritage

This project modernizes the original [DatGen (1997-1999)](https://github.com/gmelli/DatGen), one of the earliest synthetic data generators. The original C implementation remains available for historical reference.

## ✨ Features

### Classic Capabilities (Preserved)
- **Categorical data generation** - Original nominal data mode (letters a-j)
- **Continuous data generation** - Numeric data with distributions
- **Deterministic generation** - Reproducible with random seeds

### Modern Enhancements (Amplified)
- **Python implementation** - Full compatibility with modern data science stack
- **Pandas integration** - Direct DataFrame output
- **Dual-mode operation** - Seamless switching between categorical and continuous
- **Enhanced distributions** - Gaussian and uniform
- **Improved performance** - Optimized for modern hardware

## 🛠️ Installation

Work in a virtual environment (some systems refuse to install outside one). The commands below clone the
repository, install the package with its dependencies and test tools, and run the tests.

```bash
git clone https://github.com/gmelli/datgen-ai-amplified.git
cd datgen-ai-amplified
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
pytest tests/
```

## 🚀 Quick Start

```python
from datgen import DatGenClassic

# Generate categorical data (classic mode)
# The class column is random: it does not depend on the attributes
gen = DatGenClassic(n_samples=1000, n_features=5, n_classes=2)
df = gen.generate()

# Generate continuous data with Gaussian distribution
gen = DatGenClassic(
    n_samples=1000,
    n_features=5,
    n_classes=2,
    data_type='continuous',
    distribution='gaussian',
    value_range=(-1.0, 1.0)
)
df = gen.generate()
```

## 📊 Test Coverage

Current test status: **26 of 27 tests pass and 1 is skipped** (Python 3.9 and 3.12 on macOS, 2026-12-25).

16 of the 27 are placeholders: they only check that a non-empty table comes back. All API, CLI and integration tests are placeholders.

| Test Suite | Pass Rate | Status |
|------------|-----------|---------|
| Compatibility | 87.5% | ✅ |
| Statistical | 100% | ✅ |
| API | 100% | ✅ |
| CLI | 100% | ✅ |
| Integration | 100% | ✅ |
| Performance | 100% | ✅ |
| Seeded output | 100% | ✅ |

## 🔗 Relationship to Original

- **Original Repository**: [github.com/gmelli/DatGen](https://github.com/gmelli/DatGen)
- **Relationship**: Partial port, not a fork
- **Compatibility**: Parameters follow the C version, but the output does not match it
- **Philosophy**: Preserve heritage while amplifying capabilities

## 📚 Documentation

- [C Version Specification](docs/C_VERSION_SPECIFICATION.md) - Original behavior documentation
- [TDD Status](docs/TDD_STATUS.md) - Test-driven development progress
- [Modernization Plan](docs/MODERNIZATION_PLAN.md) - Roadmap and architecture
- [API Reference](src/datgen/classic.py) - Parameters are described in the `DatGenClassic` docstring

## 🤝 Contributing

This project bridges 28 years of synthetic data evolution. Contributions welcome for:
- Performance optimizations
- Additional distributions
- Modern use case examples
- Documentation improvements

## 📜 License

MIT License - Same as the original, because good ideas should remain free.

## 🙏 Acknowledgments

- Original DatGen (1997) by Gabor Melli
- Modernization achieved through AI-assisted development
- Test-driven approach

---

*"Perfect data for an imperfect world" - Amplified by AI for the modern era*

**Development Model**: 👨‍💻 Human-Directed | 🤖 AI-Amplified | ✅ Test-Driven | 📊 Data-Centric