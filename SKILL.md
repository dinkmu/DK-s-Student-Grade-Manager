---
name: student-grade-manager
description: Maintain and extend the Student Grade Manager Streamlit project, including integer mark validation, grading logic, Streamlit UI, tests, documentation, Docker, and CI.
---

# Student Grade Manager Skill

Use this skill when changing or explaining the Student Grade Manager project.
Keep changes aligned with the existing Streamlit UI and the separate domain
package.

## Project Facts

- Runtime: Python 3.10 or newer
- UI: Streamlit
- Domain package: `grade_manager/`
- Entry point: `Streamlit/grade-app.py`
- Tests: `tests/test_grading.py` and `tests/test_app.py`
- Main validation: integer marks from 0 through 100
- Records: in-memory Streamlit browser-session state
- Selection: built-in Streamlit multi-row checkboxes
- Export: UTF-8 CSV with a byte-order mark for Excel compatibility
- Illustration: `assets/grade-manager-illustration.svg`

## Workflows

### Change grading behavior

1. Update `grade_manager/grading.py`.
2. Keep `Student.mark` as `int`.
3. Verify boundaries in `tests/test_grading.py`.
4. Update the grading table in `README.md`.
5. Run Ruff and pytest.

### Change the Streamlit UI

1. Add rendering or session behavior to `grade_manager/app.py`.
2. Keep `Streamlit/grade-app.py` thin.
3. Use supported Streamlit APIs; do not use deprecated parameters.
4. Preserve the project illustration and responsive layout.
5. Use built-in dataframe row selection for record deletion.
6. Run the app with `.venv/Scripts/python.exe -m streamlit run Streamlit/grade-app.py`.
7. Check `/_stcore/health`.

### Change validation

1. Implement the rule in `normalize_name` or `normalize_mark`.
2. Raise `GradingError` for invalid domain input.
3. Keep UI error handling in `_render_add_student_form`.
4. Add positive and negative unit tests.
5. Never cast invalid decimal or text marks to integers silently.
6. Allow dots only between name characters; reject leading or trailing dots.

### Change documentation

1. Keep `README.md` accurate about setup, features, architecture, and commands.
2. Keep `Streamlit/README.md` focused on the entry point.
3. Document breaking behavior changes in the README.
4. Do not document generated `.venv`, caches, or temporary server state.

## Code Standards

- Keep functions small and focused.
- Prefer immutable `Student` and `ClassStatistics` data models.
- Use type hints for public functions and tests.
- Preserve one source of truth for grade boundaries.
- Keep UI styling in `grade_manager/app.py`.
- Do not add database or authentication features without an explicit request.
- Do not persist student records unless storage and privacy behavior are
  explicitly specified.

## Validation Commands

```powershell
.\.venv\Scripts\python.exe -m ruff check .
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m compileall -q grade_manager Streamlit tests
.\.venv\Scripts\python.exe -m streamlit run Streamlit/grade-app.py --server.headless=true --server.port=8501
```

Verify:

- 0–100 integer marks only
- Grades A through E at exact boundaries
- Invalid names and marks produce clear errors
- CSV export contains Name, Mark, and Grade columns
- A blank mark produces a validation error instead of saving grade E
- Built-in row checkboxes select individual or multiple records
- Delete selected removes only selected records
- Clearing records empties the session table
- CSV export preserves Unicode names in Excel
- Streamlit health endpoint responds with `ok`

## Completion Checklist

- Code is linted.
- Focused tests pass.
- README reflects the change.
- Deprecated Streamlit parameters are avoided.
- The app starts without runtime exceptions.
- Temporary servers are stopped after verification.
