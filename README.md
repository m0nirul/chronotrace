# Chronotrace

Chronotrace is a CLI tool for visualizing, analyzing, and debugging code execution timelines and profiling data interactively in the terminal.

## Features
- Generates interactive ASCII timelines of code execution directly in the terminal
- Aggregates and visualizes function call stacks and resource consumption over time
- Supports timeline comparative analysis between multiple runs or environments

## Installation

Clone the repository and install the dependencies:

```bash
git clone https://github.com/yourusername/chronotrace.git
cd chronotrace
pip install -r requirements.txt
```

Or install via pip using the source:

```bash
pip install .
```

## Usage

To visualize code execution of a Python script:

```bash
chronotrace run myscript.py
```

Compare profiles between two runs:

```bash
chronotrace compare run1.ctjson run2.ctjson
```

Show function call timeline interactively:

```bash
chronotrace timeline myscript.py
```

For help:

```bash
chronotrace --help
```

Chronotrace is intended to help developers uncover performance bottlenecks and logical errors by generating dynamic chronologies of function calls, resource usage, and event logs from code runs.
