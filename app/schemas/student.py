from pydantic import BaseModel, EmailStr, ConfigDict


class StudentBase(BaseModel):
    full_name: str
    email: EmailStr
    major: str
    gpa: float


class StudentCreate(StudentBase):
    pass


class StudentUpdate(StudentBase):
    pass


class StudentResponse(StudentBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
