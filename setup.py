from setuptools import setup, find_packages

setup(
    name="shellsage",
    version="0.1.0",
    description="Minimalist CLI tool to convert plain-English to shell commands using Gemini.",
    packages=find_packages(),
    entry_points={
        "console_scripts": [
            "shellsage=shellsage:main",
        ]
    },
    python_requires=">=3.8",
)
