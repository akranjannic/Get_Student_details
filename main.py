"""FastAPI application entry point for the Student Details service."""

from fastapi import FastAPI

from app.routers.students import router as students_router


def create_app() -> FastAPI:
    """Create and configure the FastAPI application instance."""
    application = FastAPI(
        title="Student Details API",
        description="REST API for retrieving student details by roll number.",
        version="1.0.0",
    )
    application.include_router(students_router)

    @application.get("/health", tags=["Health"], summary="Service health check")
    def health_check() -> dict[str, str]:
        return {"status": "ok"}

    return application


app = create_app()
