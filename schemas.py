
from pydantic import BaseModel, EmailStr


class UserProfile(BaseModel):
    name: str
    age: int
    email: EmailStr
    city: str
    profession: str | None = None
