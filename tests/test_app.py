from grade_manager.app import _build_csv, _remove_selected_students
from grade_manager.grading import Student


def test_remove_selected_students() -> None:
    students = [
        Student("Ada", 90),
        Student("Grace", 75),
        Student("Linus", 60),
    ]

    remaining = _remove_selected_students(students, [0, 2])

    assert remaining == [Student("Grace", 75)]


def test_build_csv_preserves_tamil_names_for_excel() -> None:
    csv_data = _build_csv([Student("அருள்", 87)])

    assert csv_data.startswith("\ufeff")
    assert csv_data.encode("utf-8").decode("utf-8-sig") == (
        "Name,Mark,Grade\r\nஅருள்,87,B\r\n"
    )
