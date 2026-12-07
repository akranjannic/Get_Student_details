"""Router exposing student lookup endpoints."""

from typing import Annotated

from fastapi import APIRouter, HTTPException, Path, status

from app.models import ROLL_NO_PATTERN, ErrorResponse, StudentResponse
from app.repository import get_student_by_roll_no

router = APIRouter(prefix="/students", tags=["Students"])

RollNoPath = Annotated[
    str,
    Path(
        title="Student Roll Number",
        description=(
            "Alphanumeric student roll number (1-20 characters, ASCII letters and digits "
            "only, e.g., '101' or 'CS2024001')."
        ),
        min_length=1,
        max_length=20,
        pattern=ROLL_NO_PATTERN,
    ),
]


@router.get(
    "/{roll_no}",
    response_model=StudentResponse,
    status_code=status.HTTP_200_OK,
    summary="Get student details by roll number",
    description=(
        "Retrieve a student's academic profile by their integer or alphanumeric roll "
        "number (1-20 alphanumeric characters, case-insensitive lookup)."
    ),
    responses={
        404: {
            "model": ErrorResponse,
            "description": "No student found matching the given roll number.",
        }
    },
)
def read_student_by_roll_no(roll_no: RollNoPath) -> StudentResponse:
    """Fetch student details for the validated ``roll_no`` path parameter."""
    student = get_student_by_roll_no(roll_no)
    if student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Student with roll number '{roll_no}' was not found.",
        )
    return student
