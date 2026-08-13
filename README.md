# Python Log Analyzer

A Python command-line tool for analyzing server log files.

## Features

- Counts INFO, WARNING and ERROR log entries
- Detects individual error messages
- Counts repeated errors
- Handles missing log files
- Command-line interface
- Automated tests with pytest

## Technologies

- Python 3
- Linux
- pytest
- Git
- GitHub

## Project Structure

```text
python-log-analyzer/
├── src/
│ ├── __init__.py
│ └── log_analyzer.py
├── tests/
│ └── test_log_analyzer.py
├── logs/
│ └── server.log
├── .gitignore
├── requirements.txt
└── README.md
