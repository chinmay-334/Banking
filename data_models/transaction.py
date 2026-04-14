from pydantic import BaseModel
from datetime import datetime

class Transaction(BaseModel):
    txn_id: str
    seq_id: int # NEW FIELD
    from_account: str
    to_account: str
    amount: float
    status: str
    timestamp: datetime