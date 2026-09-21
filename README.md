# System Health & Log Monitor

A lightweight Python CLI tool that monitors system health (CPU, memory, disk) and analyzes application log files for errors and warnings — built with a full CI/CD pipeline, unit tests, linting, and Docker support.

![CI](https://github.com/riaaa2511/system-health-log-monitor/actions/workflows/ci.yml/badge.svg)

## Why This Project

This project demonstrates the core skills used daily in QA, NOC, TechOps, DevOps, and Cloud roles:

- **System monitoring** — checking real-time CPU/memory/disk usage, common in NOC/TechOps
- **Log analysis** — parsing logs for errors, a core TechOps/DevOps troubleshooting task
- **Automated testing** — unit tests with `pytest`, reflecting QA practices
- **CI/CD automation** — GitHub Actions pipeline that lints and tests on every push/PR
- **Containerization** — Dockerized for consistent deployment across environments

## Features

- `health` command — real-time CPU, memory, and disk usage with configurable alert thresholds
- `logs` command — parses a log file and summarizes INFO/WARNING/ERROR counts, listing all error lines
- Full unit test coverage for both modules
- Pylint-compliant codebase with a custom `.pylintrc`
- GitHub Actions CI pipeline testing across Python 3.10, 3.11, and 3.12
- Dockerfile for containerized execution

## Project Structure

```
portfolio-project/
├── src/
│   ├── cli.py              # CLI entry point
│   ├── system_monitor.py    # CPU/memory/disk health checks
│   └── log_analyzer.py       # Log parsing and summarization
├── tests/
│   ├── test_system_monitor.py
│   └── test_log_analyzer.py
├── sample_logs/
│   └── sample.log            # Example log file for demo
├── .github/workflows/ci.yml    # GitHub Actions CI pipeline
├── .pylintrc                    # Pylint configuration
├── Dockerfile
├── requirements.txt
└── README.md
```

## Getting Started

### Prerequisites
- Python 3.10+
- pip

### Installation
```bash
git clone https://github.com/riaaa2511system-health-log-monitor.git
cd system-health-log-monitor
pip install -r requirements.txt
```

### Usage

**Check system health:**
```bash
python -m src.cli health --threshold 80
```

**Analyze a log file:**
```bash
python -m src.cli logs --file sample_logs/sample.log
```

### Running Tests
```bash
pytest
```

### Running Lint
```bash
pylint src
```

### Running with Docker
```bash
docker build -t health-monitor .
docker run health-monitor health
docker run -v $(pwd)/sample_logs:/app/sample_logs health-monitor logs --file sample_logs/sample.log
```

## CI/CD Pipeline

Every push and pull request to `main` automatically triggers:
1. Checkout code
2. Set up Python (tested against 3.10, 3.11, 3.12)
3. Install dependencies
4. Run Pylint for code quality
5. Run the full pytest suite

See `.github/workflows/ci.yml` for the full pipeline definition.

## Possible Future Enhancements
- Send real alerts via email/Slack webhook when thresholds are breached
- Add a `--json` output mode for integration with monitoring dashboards
- Deploy as a scheduled AWS Lambda function for cloud-native monitoring
- Add code coverage reporting (`pytest-cov`) with a coverage badge

## Author
Riya Gupta — [LinkedIn](https://www.linkedin.com/in/riya-gupta-02733924a/) | [GitHub](#)
