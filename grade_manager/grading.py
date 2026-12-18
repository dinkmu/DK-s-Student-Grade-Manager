"""Domain logic for the Student Grade Manager."""

from collections.abc import Iterable
from dataclasses import dataclass
from statistics import fmean
from unicodedata import category


class GradingError(ValueError):
    """Raised when student input cannot be accepted."""


@dataclass(frozen=True, slots=True)
class Student:
    """An immutable student record."""

    name: str
    mark: int

    @property
    def grade(self) -> str:
        return calculate_grade(self.mark)


@dataclass(frozen=True, slots=True)
class ClassStatistics:
    """Summary values for a collection of students."""

    average: float
    highest: int
    lowest: int
    count: int


def normalize_name(name: str) -> str:
    """Validate and normalize a student's name."""

    normalized = name.strip()
    if not normalized:
        raise GradingError("Name cannot be empty.")
    if normalized.startswith(".") or normalized.endswith("."):
        raise GradingError("Name cannot start or end with a dot.")
    allowed_punctuation = ".-'’"
    if not all(
        character.isalpha()
        or character.isspace()
        or character in allowed_punctuation
        or category(character).startswith("M")
        for character in normalized
    ):
        raise GradingError(
            "Name can only contain letters, spaces, dots, hyphens, "
            "apostrophes, and combining marks."
        )
    return " ".join(normalized.split())


def normalize_mark(mark: int) -> int:
    """Validate and return an integer mark."""

    if isinstance(mark, bool) or not isinstance(mark, int):
        raise GradingError("Mark must be a whole number.")
    if mark < 0 or mark > 100:
        raise GradingError("Mark must be between 0 and 100.")
    return mark


def calculate_grade(mark: int) -> str:
    """Return the letter grade for an inclusive percentage mark."""

    if isinstance(mark, bool) or not isinstance(mark, int):
        raise GradingError("Mark must be a whole number.")
    if mark < 0 or mark > 100:
        raise GradingError("Mark must be between 0 and 100.")
    if mark >= 90:
        return "A"
    if mark >= 80:
        return "B"
    if mark >= 70:
        return "C"
    if mark >= 60:
        return "D"
    return "E"


def calculate_class_statistics(
    students: Iterable[Student],
) -> ClassStatistics:
    """Calculate summary statistics for one or more students."""

    records = list(students)
    if not records:
        raise GradingError("At least one student is required.")

    marks = [student.mark for student in records]
    return ClassStatistics(
        average=fmean(marks),
        highest=max(marks),
        lowest=min(marks),
        count=len(records),
    )
