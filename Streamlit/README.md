# Streamlit Entry Point

Run the application from the repository root:

```bash
python -m streamlit run Streamlit/grade-app.py
```

The entry-point file is intentionally thin. Domain behavior and validation live
in the `grade_manager` package. See the repository [README](../README.md) for
setup, testing, Docker, and project conventions.
