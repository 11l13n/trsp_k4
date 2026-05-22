from itertools import count
from threading import Lock

from fastapi import Depends, FastAPI, HTTPException, Response
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.exceptions import CustomExceptionA, CustomExceptionB
from app.models import Product
from app.schemas import (
    ErrorResponse,
    ProductOut,
    UserIn,
    UserOut,
    UserValidationIn,
    UserValidationOut,
    ValidationErrorItem,
    ValidationErrorResponse,
)

app = FastAPI(title="KR4 FastAPI: миграции, ошибки и тесты")

db: dict[int, dict] = {}
_id_seq = count(start=1)
_id_lock = Lock()


def next_user_id() -> int:
    with _id_lock:
        return next(_id_seq)


@app.exception_handler(CustomExceptionA)
async def custom_exception_a_handler(_, exc: CustomExceptionA):
    print(f"CustomExceptionA: {exc.message}")
    return JSONResponse(
        status_code=exc.status_code,
        content=ErrorResponse(
            error=exc.error,
            message=exc.message,
            status_code=exc.status_code,
        ).model_dump(),
    )


@app.exception_handler(CustomExceptionB)
async def custom_exception_b_handler(_, exc: CustomExceptionB):
    print(f"CustomExceptionB: {exc.message}")
    return JSONResponse(
        status_code=exc.status_code,
        content=ErrorResponse(
            error=exc.error,
            message=exc.message,
            status_code=exc.status_code,
        ).model_dump(),
    )


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(_, exc: RequestValidationError):
    details = []
    for error in exc.errors():
        loc = ".".join(str(part) for part in error["loc"] if part != "body")
        details.append(ValidationErrorItem(field=loc, message=error["msg"]))

    return JSONResponse(
        status_code=422,
        content=ValidationErrorResponse(
            message="Данные не прошли валидацию. FastAPI сказал: ну камон.",
            details=details,
        ).model_dump(),
    )


@app.get("/")
def root():
    return {"message": "FastAPI жив, миграции не грустят"}


@app.get("/products", response_model=list[ProductOut])
def list_products(session: Session = Depends(get_db)):
    return session.scalars(select(Product).order_by(Product.id)).all()


@app.get(
    "/check-condition",
    responses={400: {"model": ErrorResponse}},
)
def check_condition(value: int):
    if value < 10:
        raise CustomExceptionA("value должен быть не меньше 10")
    return {"message": "Условие выполнено, всё чётко", "value": value}


@app.get(
    "/custom-resource/{resource_id}",
    responses={404: {"model": ErrorResponse}},
)
def get_custom_resource(resource_id: int):
    if resource_id != 1:
        raise CustomExceptionB(f"Ресурс {resource_id} не найден")
    return {"id": 1, "title": "Демонстрационный ресурс"}


@app.post(
    "/validate-user",
    response_model=UserValidationOut,
    responses={422: {"model": ValidationErrorResponse}},
)
def validate_user(user: UserValidationIn):
    return user


@app.post("/users", response_model=UserOut, status_code=201)
def create_user(user: UserIn):
    user_id = next_user_id()
    db[user_id] = user.model_dump()
    return {"id": user_id, **db[user_id]}


@app.get("/users/{user_id}", response_model=UserOut)
def get_user(user_id: int):
    if user_id not in db:
        raise HTTPException(status_code=404, detail="User not found")
    return {"id": user_id, **db[user_id]}


@app.delete("/users/{user_id}", status_code=204)
def delete_user(user_id: int):
    if db.pop(user_id, None) is None:
        raise HTTPException(status_code=404, detail="User not found")
    return Response(status_code=204)
