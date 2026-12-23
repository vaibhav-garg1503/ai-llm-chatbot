import pytest
from pydantic import ValidationError
from schemas import UserProfile


def test_valid_user():
    user = UserProfile(
        name="Rahul",
        age=23,
        email="rahul@gmail.com",
        city="Delhi",
        profession="Java Developer"
    )

    assert user.name == "Rahul"
    assert user.age == 23
    assert user.email == "rahul@gmail.com"


def test_invalid_email():
    with pytest.raises(ValidationError):
        UserProfile(
            name="Rahul",
            age=23,
            email="invalid-email",
            city="Delhi"
        )

def test_invalid_age():
    with pytest.raises(ValidationError):
        UserProfile(
            name="Rahul",
            age="twenty-three",
            email="rahul@gmail.com",
            city="Delhi"
        )

def test_optional_profession():
    user = UserProfile(
        name="Rahul",
        age=23,
        email="rahul@gmail.com",
        city="Delhi"
    )

    assert user.profession is None