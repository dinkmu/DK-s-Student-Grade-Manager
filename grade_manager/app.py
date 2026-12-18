"""Streamlit user interface for the Student Grade Manager."""

from __future__ import annotations

import csv
from io import StringIO
from pathlib import Path

import streamlit as st

from .grading import (
    GradingError,
    Student,
    calculate_class_statistics,
    normalize_mark,
    normalize_name,
)

ASSET_PATH = (
    Path(__file__).resolve().parent.parent
    / "assets"
    / "grade-manager-illustration.svg"
)


def _inject_styles() -> None:
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@700;800&display=swap');

        html, body, [class*="css"] {
            font-family: 'DM Sans', sans-serif;
        }

        .stApp {
            background:
                radial-gradient(
                    circle at 92% 8%,
                    rgba(255, 177, 92, 0.16),
                    transparent 20rem
                ),
                linear-gradient(135deg, #f7f9fd 0%, #eef3fb 100%);
        }

        .block-container {
            max-width: 1180px;
            padding-top: 2.25rem;
            padding-bottom: 3rem;
        }

        [data-testid="stHeader"] {
            background: transparent;
        }

        [data-testid="stAppViewContainer"] {
            color: #172033;
        }

        [data-testid="stVerticalBlockBorderWrapper"] {
            border: 1px solid rgba(25, 60, 120, 0.08) !important;
            border-radius: 22px !important;
            background: rgba(255, 255, 255, 0.92);
            box-shadow: 0 14px 35px rgba(44, 70, 112, 0.08);
            overflow: hidden;
        }

        [data-testid="stForm"] {
            border: 0;
            padding: 0;
        }

        h1, h2, h3 {
            font-family: 'Manrope', sans-serif;
            color: #193c78;
        }

        h1 {
            font-size: clamp(2rem, 4vw, 3.2rem);
            letter-spacing: -0.04em;
            margin-bottom: 0.25rem;
        }

        .hero-panel {
            min-height: 280px;
            display: flex;
            flex-direction: column;
            justify-content: center;
        }

        .eyebrow {
            display: inline-flex;
            align-items: center;
            width: fit-content;
            margin-bottom: 1rem;
            padding: 0.42rem 0.75rem;
            border-radius: 999px;
            background: #e9f0fc;
            color: #193c78;
            font-size: 0.78rem;
            font-weight: 800;
            letter-spacing: 0.08em;
            text-transform: uppercase;
        }

        .hero-copy {
            max-width: 620px;
            color: #5a6678;
            font-size: 1.05rem;
            line-height: 1.65;
        }

        [data-testid="stTextInput"] input,
        [data-testid="stNumberInput"] input {
            border-radius: 12px;
            border: 1px solid #dbe3ef;
            min-height: 48px;
        }

        [data-testid="stFormSubmitButton"] button,
        [data-testid="stDownloadButton"] button,
        [data-testid="stButton"] button {
            border-radius: 12px;
            min-height: 46px;
            font-weight: 700;
        }

        [data-testid="stMetric"] {
            border: 1px solid #e5ebf4;
            border-radius: 16px;
            padding: 1rem;
            background: #f9fbff;
        }

        [data-testid="stDataFrame"] {
            border: 1px solid #e5ebf4;
            border-radius: 14px;
            overflow: hidden;
        }

        [data-testid="stAlert"] {
            border-radius: 12px;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def _initialize_state() -> None:
    if "students" not in st.session_state:
        st.session_state.students = []


def _render_add_student_form() -> None:
    st.markdown("### Add a student")
    st.caption("Enter the student's name and final mark.")
    with st.form("add_student_form", clear_on_submit=True):
        col1, col2 = st.columns([3, 1], vertical_alignment="bottom")
        with col1:
            name = st.text_input(
                "Student name",
                placeholder="For example, Ada Lovelace",
            )
        with col2:
            mark = st.number_input(
                "Mark",
                min_value=0,
                max_value=100,
                step=1,
                format="%d",
                value=None,
            )
        submitted = st.form_submit_button(
            "Add student",
            type="primary",
            width="stretch",
        )

    if submitted:
        try:
            normalized_name = normalize_name(name)
            normalized_mark = normalize_mark(mark)
            st.session_state.students.append(
                Student(normalized_name, normalized_mark)
            )
            st.success(
                f"Added {normalized_name} with mark {normalized_mark}."
            )
        except GradingError as error:
            st.error(str(error))


def _build_csv(students: list[Student]) -> str:
    output = StringIO()
    writer = csv.DictWriter(output, fieldnames=["Name", "Mark", "Grade"])
    writer.writeheader()
    for student in students:
        writer.writerow(
            {
                "Name": student.name,
                "Mark": student.mark,
                "Grade": student.grade,
            }
        )
    return "\ufeff" + output.getvalue()


def _remove_selected_students(
    students: list[Student], selected_rows: list[int]
) -> list[Student]:
    selected = set(selected_rows)
    return [
        student
        for index, student in enumerate(students)
        if index not in selected
    ]


def _delete_selected() -> None:
    selection = st.session_state.student_results.get("selection", {})
    selected_rows = selection.get("rows", [])
    if selected_rows:
        st.session_state.students = _remove_selected_students(
            st.session_state.students, selected_rows
        )
    st.session_state.student_results = {
        "selection": {"rows": []},
    }


def _render_results(students: list[Student]) -> None:
    st.markdown("### Student results")
    if not students:
        st.info("No student records yet. Add your first student above.")
        return

    table_data = [
        {
            "Name": student.name,
            "Mark": student.mark,
            "Grade": student.grade,
        }
        for student in students
    ]
    selection = st.dataframe(
        table_data,
        width="stretch",
        hide_index=True,
        selection_mode="multi-row",
        on_select="rerun",
        key="student_results",
    )
    selected_rows = selection["selection"]["rows"]

    st.button(
        "Delete selected",
        disabled=not selected_rows,
        on_click=_delete_selected,
        width="stretch",
    )

    statistics = calculate_class_statistics(students)
    st.markdown("### Class statistics")
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Students", statistics.count)
    col2.metric("Average", f"{statistics.average:.1f}")
    col3.metric("Highest", statistics.highest)
    col4.metric("Lowest", statistics.lowest)

    action_col1, action_col2 = st.columns(2)
    with action_col1:
        st.download_button(
            "Download CSV",
            data=_build_csv(students),
            file_name="student-grades.csv",
            mime="text/csv",
        )
    with action_col2:
        if st.button("Clear all records"):
            st.session_state.students = []
            st.rerun()


def main() -> None:
    st.set_page_config(
        page_title="Student Grade Manager",
        page_icon="🎓",
        layout="wide",
        initial_sidebar_state="collapsed",
    )
    _initialize_state()
    _inject_styles()

    left, right = st.columns([1.5, 1], vertical_alignment="center")
    with left:
        st.markdown('<div class="hero-panel">', unsafe_allow_html=True)
        st.markdown(
            '<span class="eyebrow">Academic performance dashboard</span>',
            unsafe_allow_html=True,
        )
        st.markdown("# DK's Student Grade Manager")
        st.markdown(
            '<p class="hero-copy">'
            "Capture student marks, calculate grades automatically, "
            "and turn class results into a clear, exportable report.</p>",
            unsafe_allow_html=True,
        )
        st.markdown("</div>", unsafe_allow_html=True)
    with right:
        st.image(str(ASSET_PATH), width="stretch")

    st.markdown('<div style="height: 0.5rem"></div>', unsafe_allow_html=True)
    with st.container(border=True):
        st.markdown(
            '<div style="padding: 0.25rem 1.25rem 1.25rem">',
            unsafe_allow_html=True,
        )
        _render_add_student_form()
        st.markdown("</div>", unsafe_allow_html=True)
    with st.container(border=True):
        st.markdown(
            '<div style="padding: 0.25rem 1.25rem 1.25rem">',
            unsafe_allow_html=True,
        )
        _render_results(st.session_state.students)
        st.markdown("</div>", unsafe_allow_html=True)
