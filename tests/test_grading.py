import pytest

from grade_manager.grading import (
    GradingError,
    Student,
    calculate_class_statistics,
    calculate_grade,
    normalize_mark,
    normalize_name,
)


@pytest.mark.parametrize(
    ("mark", "grade"),
    [
        (100, "A"),
        (90, "A"),
        (89, "B"),
        (80, "B"),
        (79, "C"),
        (70, "C"),
        (69, "D"),
        (60, "D"),
        (59, "E"),
        (0, "E"),
    ],
)
def test_calculate_grade_boundaries(mark: int, grade: str) -> None:
    assert calculate_grade(mark) == grade


@pytest.mark.parametrize("mark", [-1, 101, 83.5, True])
def test_calculate_grade_rejects_invalid_marks(mark: object) -> None:
    with pytest.raises(GradingError):
        calculate_grade(mark)  # type: ignore[arg-type]


def test_normalize_name() -> None:
    assert normalize_name("  Ada   Lovelace  ") == "Ada Lovelace"


@pytest.mark.parametrize(
    "name",
    [
        "S. Kumar",
        "A.B",
        "Anne-Marie",
        "O'Connor",
        "தமிழ்",
    ],
)
def test_normalize_name_accepts_supported_names(name: str) -> None:
    assert normalize_name(name) == name


@pytest.mark.parametrize(
    "name",
    [
        "",
        "   ",
        ".Kumar",
        "Kumar.",
        "Ada123",
        "Ada@Lovelace",
    ],
)
def test_normalize_name_rejects_invalid_names(name: str) -> None:
    with pytest.raises(GradingError):
        normalize_name(name)


def test_normalize_mark() -> None:
    assert normalize_mark(90) == 90


@pytest.mark.parametrize("mark", [-1, 101, 83.5, True, "90", None])
def test_normalize_mark_rejects_invalid_values(mark: object) -> None:
    with pytest.raises(GradingError):
        normalize_mark(mark)  # type: ignore[arg-type]


def test_calculate_class_statistics() -> None:
    statistics = calculate_class_statistics(
        [Student("Ada", 90), Student("Grace", 75), Student("Linus", 60)]
    )

    assert statistics.count == 3
    assert statistics.average == pytest.approx(75.0)
    assert statistics.highest == 90
    assert statistics.lowest == 60


def test_calculate_class_statistics_requires_a_student() -> None:
    with pytest.raises(GradingError):
        calculate_class_statistics([])
