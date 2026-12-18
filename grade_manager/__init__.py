"""Core package for the Student Grade Manager."""

from .grading import (
    ClassStatistics,
    GradingError,
    Student,
    calculate_class_statistics,
    calculate_grade,
    normalize_mark,
    normalize_name,
)

__all__ = [
    "ClassStatistics",
    "GradingError",
    "Student",
    "calculate_class_statistics",
    "calculate_grade",
    "normalize_mark",
    "normalize_name",
]
