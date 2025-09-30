from typing import Optional
from pydantic import BaseModel


class Token(BaseModel):
    """Response model for login endpoint."""
    access_token: str
    token_type: str


class TokenData(BaseModel):
    """Data extracted from JWT token."""
    username: Optional[str] = None