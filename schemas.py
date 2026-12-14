from pydantic import BaseModel, ConfigDict, EmailStr


# Input Schema
class BlogCreate(BaseModel):
    title: str
    content: str


class BlogUpdate(BaseModel):
    title: str
    content: str


# Output Schema
class BlogResponse(BaseModel):
    id: int
    title: str
    content: str
    user_id: int

    model_config = ConfigDict(from_attributes=True)

class BlogPaginationResponse(BaseModel):
    data: list[BlogResponse]
    page: int
    limit: int
    total: int


# Blog Creation Response
class BlogCreateResponse(BaseModel):
    message: str
    blog: BlogResponse


# User Input Schema
class CreateUser(BaseModel):
    name: str
    email: EmailStr
    password: str

# User Login Schema
class UserLogin(BaseModel):
    email: EmailStr
    password: str

# User Output Schema
class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr

    model_config = ConfigDict(from_attributes=True)
