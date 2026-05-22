import pytest

from app.main import db


@pytest.fixture(autouse=True)
def clean_users_db():
    db.clear()
    yield
    db.clear()
