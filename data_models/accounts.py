from pydantic import BaseModel

class Account(BaseModel):
    account_id: str
    user_id: str
    balance: float