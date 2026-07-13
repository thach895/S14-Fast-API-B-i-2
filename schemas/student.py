from pydantic import BaseModel


class StudentCreate(BaseModel):
    full_name: str
    email: str
    major: str
    gpa: float


class StudentResponse(StudentCreate):
    id: int

    class Config:
        from_attributes = True