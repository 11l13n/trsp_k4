from typing import Optional

from pydantic import BaseModel, ConfigDict, EmailStr, conint, constr


class ErrorResponse(BaseModel):
    error: str
    message: str
    status_code: int


class ValidationErrorItem(BaseModel):
    field: str
    message: str


class ValidationErrorResponse(BaseModel):
    error: str = "validation_error"
    message: str
    status_code: int = 422
    details: list[ValidationErrorItem]


class ProductOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    price: float
    count: int
    description: str


class UserValidationIn(BaseModel):
    username: str
    age: conint(gt=18)
    email: EmailStr
    password: constr(min_length=8, max_length=16)
    phone: Optional[str] = "Unknown"


class UserValidationOut(BaseModel):
    username: str
    age: int
    email: EmailStr
    phone: Optional[str]


class UserIn(BaseModel):
    username: str
    age: int


class UserOut(BaseModel):
    id: int
    username: str
    age: int
