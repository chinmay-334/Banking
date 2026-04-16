import time
import uuid

def create_event(event_type, account_id, amount):
    return {
        "event_id": str(uuid.uuid4()),
        "event_type": event_type,
        "account_id": account_id,
        "amount": amount,
        "timestamp": time.time()
    }