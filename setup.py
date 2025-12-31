#!/usr/bin/env python3
"""
Setup script for Visual QC Inspector
Provides easy installation and distribution capabilities.
"""

from setuptools import setup, find_packages
import os

# Read the README file
def read_readme():
    with open("README.md", "r", encoding="utf-8") as fh:
        return fh.read()

# Read requirements
def read_requirements():
    with open("requirements.txt", "r", encoding="utf-8") as fh:
        return [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="visual-qc-inspector",
    version="1.0.0",
    author="Visual QC Inspector Team",
    author_email="support@visual-qc-inspector.com",
    description="A powerful desktop application for automated quality control using computer vision and AI",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    url="https://github.com/your-username/visual-qc-inspector",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Manufacturing",
        "Intended Audience :: Science/Research",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Scientific/Engineering :: Image Processing",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    python_requires=">=3.8",
    install_requires=read_requirements(),
    extras_require={
        "dev": [
            "pytest>=6.0",
            "pytest-qt>=4.0",
            "black>=22.0",
            "flake8>=4.0",
            "mypy>=0.950",
        ],
        "gpu": [
            "torch>=1.12.0+cu116",
            "torchvision>=0.13.0+cu116",
        ],
    },
    entry_points={
        "console_scripts": [
            "qc-inspector=main:main",
        ],
    },
    include_package_data=True,
    package_data={
        "": ["*.md", "*.txt", "*.yml", "*.yaml"],
    },
    keywords="computer-vision, quality-control, defect-detection, yolo, manufacturing, ai",
    project_urls={
        "Bug Reports": "https://github.com/your-username/visual-qc-inspector/issues",
        "Source": "https://github.com/your-username/visual-qc-inspector",
        "Documentation": "https://github.com/your-username/visual-qc-inspector/blob/main/README.md",
    },
) 