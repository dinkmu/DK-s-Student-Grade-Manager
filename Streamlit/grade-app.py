"""Streamlit entry point."""

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from grade_manager.app import main  # noqa: E402, I001


if __name__ == "__main__":
    main()