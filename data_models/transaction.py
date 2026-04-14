from pydantic import BaseModel
from datetime import datetime

class Transaction(BaseModel):
    txn_id: str
    from_account: str
    to_account: str
    amount: float
    status: str
    timestamp: datetime