from pydantic import BaseModel


class globalInquiry(BaseModel):
    name: str
    email: str
    division: str
    inquiry: str
