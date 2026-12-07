"""Pydantic models and validation constants for the Student Details API."""

from pydantic import BaseModel, ConfigDict, EmailStr, Field

ROLL_NO_PATTERN = r"^[A-Za-z0-9]{1,20}$"


class StudentResponse(BaseModel):
    """Schema representing student details returned by the API."""

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "roll_no": "CS2024001",
                "name": "Aarav Sharma",
                "course": "B.Tech",
                "department": "Computer Science & Engineering",
                "year": 2,
                "semester": 4,
                "email": "aarav.sharma@university.edu",
            }
        }
    )

    roll_no: str = Field(
        ...,
        description="Unique alphanumeric student roll number (e.g. '101' or 'CS2024001').",
        pattern=ROLL_NO_PATTERN,
    )
    name: str = Field(..., min_length=1, description="Full name of the student.")
    course: str = Field(..., min_length=1, description="Enrolled degree or program.")
    department: str = Field(..., min_length=1, description="Academic department.")
    year: int = Field(..., ge=1, le=6, description="Current academic year of study.")
    semester: int = Field(..., ge=1, le=12, description="Current academic semester.")
    email: EmailStr = Field(..., description="Official student email address.")


class ErrorResponse(BaseModel):
    """Standard error payload returned for HTTP error responses."""

    detail: str = Field(..., description="Human-readable explanation of the error.")
