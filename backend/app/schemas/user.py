from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator


class UserCreate(BaseModel):
    username: str = Field(min_length=3, max_length=30)
    password: str = Field(min_length=8)
    full_name: str = Field(min_length=2, max_length=100)
    email: EmailStr

    @field_validator("password")
    @classmethod
    def check_password(cls, password) -> str:
        if len(password.encode("utf-8")) > 72:
            raise ValueError("Превышен размер строки пароля")
        return password


class UserOut(BaseModel):
    id: int
    username: str
    full_name: str
    email: EmailStr
    role: str
    is_active: bool
    model_config = ConfigDict(from_attributes=True)
