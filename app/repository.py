"""In-memory student repository providing sample student data out of the box."""

from app.models import StudentResponse

_SAMPLE_STUDENTS: tuple[StudentResponse, ...] = (
    StudentResponse(
        roll_no="101",
        name="Ananya Verma",
        course="B.Tech",
        department="Computer Science & Engineering",
        year=1,
        semester=2,
        email="ananya.verma@university.edu",
    ),
    StudentResponse(
        roll_no="102",
        name="Rohan Kulkarni",
        course="B.Sc",
        department="Mathematics",
        year=2,
        semester=3,
        email="rohan.kulkarni@university.edu",
    ),
    StudentResponse(
        roll_no="CS2024001",
        name="Aarav Sharma",
        course="B.Tech",
        department="Computer Science & Engineering",
        year=2,
        semester=4,
        email="aarav.sharma@university.edu",
    ),
    StudentResponse(
        roll_no="EC2023015",
        name="Meera Nair",
        course="B.Tech",
        department="Electronics & Communication Engineering",
        year=3,
        semester=6,
        email="meera.nair@university.edu",
    ),
    StudentResponse(
        roll_no="ME2022042",
        name="Vikram Patel",
        course="M.Tech",
        department="Mechanical Engineering",
        year=2,
        semester=4,
        email="vikram.patel@university.edu",
    ),
)

_STUDENTS_BY_ROLL_NO: dict[str, StudentResponse] = {
    student.roll_no.upper(): student for student in _SAMPLE_STUDENTS
}


def get_student_by_roll_no(roll_no: str) -> StudentResponse | None:
    """Return a student matching ``roll_no`` (case-insensitive), or ``None`` if absent."""
    normalized = roll_no.strip().upper()
    return _STUDENTS_BY_ROLL_NO.get(normalized)
