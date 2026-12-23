from pydantic import BaseModel, Field, EmailStr, field_validator


class User(BaseModel):
    name: str = Field(min_length=2)
    age: int = Field(ge=18, le=60)
    email: EmailStr
    city: str | None = None

    @field_validator("name")
    @classmethod
    def validate_name(cls, value):
        if not value.replace(" ", "").isalpha():
            raise ValueError("Name must contain only letters")
        return value


user = User(
    name="Vaibhav Garg",
    age=23,
    email="vaibhav@gmail.com",
    city="Gwalior"
)

print(user)
print(user.model_dump())