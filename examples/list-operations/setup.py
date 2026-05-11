#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="list-operations",
    version="1.0.0",
    author="OpenClaw Assistant",
    author_email="openclaw@github.com",
    description="A comprehensive Python module for list manipulation operations",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/ErinLqq/openclaw-skills-test",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    python_requires=">=3.7",
    keywords="list, operations, minimum, value, retrieval, python, utility",
    project_urls={
        "Bug Reports": "https://github.com/ErinLqq/openclaw-skills-test/issues",
        "Source": "https://github.com/ErinLqq/openclaw-skills-test",
    },
)