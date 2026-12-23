from pydantic import BaseModel, EmailStr


class UserProfile(BaseModel):
    name: str
    age: int
    email: EmailStr
    city: str

json_data = """
{
    "name": "Rahul",
    "age": "twenty-three",
    "email": "rahul@gmail.com",
    "city": "Delhi"
}
"""

from pydantic import ValidationError

try:
    user = UserProfile.model_validate_json(json_data)

    print("Validated Object:")
    print(user)

    print("\nPython Dictionary:")
    print(user.model_dump())

except ValidationError as error:
    print("\nInvalid Data Received!")
    print(error)