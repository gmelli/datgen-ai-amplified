"""Setup configuration for datgen-ai-amplified"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="datgen-ai-amplified",
    version="4.0.0",
    author="Gabor Melli",
    author_email="support@datasetgenerator.com",
    description="AI-amplified modernization of DatGen (1997) synthetic data generator",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/gmelli/datgen-ai-amplified",
    project_urls={
        "Bug Tracker": "https://github.com/gmelli/datgen-ai-amplified/issues",
        "Original": "https://github.com/gmelli/DatGen",
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Development Status :: 4 - Beta",
        "Intended Audience :: Science/Research",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
    ],
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    python_requires=">=3.8",
    install_requires=[
        "numpy>=1.20.0",
        "pandas>=1.3.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "pytest-cov>=3.0.0",
        ],
    },
)