from pydantic import BaseModel, Field, EmailStr

class Customer(BaseModel):
    name: str = Field(min_length=1)
    age: int = Field(ge=0)
    email: EmailStr
