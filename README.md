# DK's Student Grade Manager

![Student Grade Manager illustration](assets/grade-manager-illustration.svg)

DK's Student Grade Manager is a modern Streamlit application for recording
student names and whole-number marks, calculating letter grades, reviewing class
statistics, and exporting grade reports as CSV.

## Features

- Modern, responsive academic dashboard
- Student name validation for letters, whitespace, dots, hyphens,
  apostrophes, and combining marks
- Required integer marks from 0 through 100
- Automatic letter-grade calculation
- Student count and class average
- Highest and lowest mark metrics
- Built-in row checkboxes for selecting one or more students
- Delete selected records without clearing unrelated entries
- CSV report download with Excel-compatible UTF-8 encoding
- Clear-all action
- Browser-session state
- Modular domain and Streamlit UI packages
- Unit tests, Ruff linting, Docker, and GitHub Actions

## Technology

- Python 3.10 or newer
- Streamlit
- pytest and pytest-cov
- Ruff
- Docker
- GitHub Actions

## Project Structure

```text
.
├── .github/
│   └── workflows/
│       └── ci.yml
├── .streamlit/
│   └── config.toml
├── assets/
│   └── grade-manager-illustration.svg
├── grade_manager/
│   ├── __init__.py
│   ├── app.py
│   └── grading.py
├── Streamlit/
│   ├── grade-app.py
│   └── README.md
├── tests/
│   └── test_grading.py
├── Dockerfile
├── Makefile
├── SKILL.md
├── pyproject.toml
├── requirements.txt
└── requirements-dev.txt
```

## Quick Start

### Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements-dev.txt
python -m streamlit run Streamlit/grade-app.py
```

### macOS or Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements-dev.txt
python -m streamlit run Streamlit/grade-app.py
```

Open `http://localhost:8501` after Streamlit starts.

## Using the Application

1. Enter a student name containing supported letters and punctuation.
2. Enter a required whole-number mark from 0 through 100.
3. Select **Add student**.
4. Review the student table and class statistics.
5. Tick one or more row checkboxes and select **Delete selected** to remove
   specific records.
6. Download the records with **Download CSV**.
7. Remove all session records with **Clear all records**.

Names are trimmed and normalized. Repeated names are allowed because each valid
submission creates a separate student record.

Names may contain dots, hyphens, apostrophes, and Unicode combining marks.
A dot cannot be the first or last character. Examples include `S. Kumar`,
`Anne-Marie`, `O'Connor`, and `தமிழ்`.

## Grading Scale

| Grade | Integer mark |
| --- | --- |
| A | 90–100 |
| B | 80–89 |
| C | 70–79 |
| D | 60–69 |
| E | 0–59 |

Decimal values, boolean values, text values, out-of-range values, blank names,
and blank marks are rejected.

CSV exports begin with a UTF-8 byte-order mark so Excel detects and displays
Unicode names correctly.

## Development Commands

Run lint checks:

```bash
ruff check .
```

Run tests:

```bash
pytest -q
```

Run tests with coverage:

```bash
pytest --cov=grade_manager --cov-report=term-missing
```

The Makefile provides equivalent shortcuts:

```bash
make lint
make test
make run
```

## Docker

Build and run the application:

```bash
docker build -t student-grade-manager .
docker run --rm -p 8501:8501 student-grade-manager
```

Open `http://localhost:8501`.

The container runs the Streamlit entry point on `0.0.0.0:8501` and includes a
health check for `/_stcore/health`.

## Data Storage

Student records exist only in Streamlit browser-session state. They are cleared
by a browser-session reset or server restart. Use CSV export to preserve a
report outside the application.

## Architecture

- `grade_manager/grading.py` contains validation and grading domain logic.
- `grade_manager/app.py` contains Streamlit rendering and session-state behavior.
- `Streamlit/grade-app.py` is the thin executable entry point.
- `tests/test_grading.py` verifies grade boundaries and invalid inputs.
- `tests/test_app.py` verifies selected-record deletion and Unicode CSV export.
- `assets/grade-manager-illustration.svg` supplies the project-specific header
  illustration.

## Continuous Integration

GitHub Actions tests Python 3.10, 3.11, and 3.12. Every run installs
`requirements-dev.txt`, executes Ruff, and runs the pytest suite.

## Contributing

Before submitting changes:

1. Install development dependencies.
2. Keep domain logic independent of Streamlit where practical.
3. Add focused tests for behavior changes.
4. Run Ruff and pytest.
5. Verify the Streamlit app through `/` and `/_stcore/health`.
