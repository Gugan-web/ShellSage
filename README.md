# ShellSage

ShellSage is an interactive, OS-aware CLI tool that translates plain English instructions into shell commands and safely runs them. Under the hood, it dynamically detects your operating system and generates native commands.

## Requirements
- Python 3.8+

## Installation

Install ShellSage globally via pip in the root directory:

```bash
pip install -e .
```

## First Setup (Dual Engine)
When you run ShellSage for the first time, you can choose your AI backend:
1. **Gemini Engine**: Fast, cloud-based. Requires a free Gemini API key.
2. **Ollama Engine**: Highly private, 100% offline. Running Ollama requires heavier system resources. If you don't have Ollama installed, ShellSage will automatically download and install it for you!

```bash
Welcome to ShellSage Setup! \u2728
To get started, please choose your preferred AI engine:

[1] Gemini (Cloud) - Fast, lightweight, highly accurate.
[2] Ollama (Local) - 100% Offline, runs locally (requires downloading a large model).
```

## Usage

ShellSage acts as an interactive wizard. It will present the generated command alongside a plain-English explanation of exactly what it will do before it runs.

```bash
$ shellsage "find all pdf files larger than 10MB"

Command: Get-ChildItem -Path . -Recurse -Filter *.pdf | Where-Object { $_.Length -gt 10MB }
Explanation: This PowerShell command recursively searches the current directory for PDF files that are larger than 10 Megabytes.

Do you want to run this? [y/N]: y
```

### Safety Features
ShellSage inspects the command before running. If it detects a potentially destructive action, it will highlight the danger in bright red for you.
