from consumer.validator import validate_transaction
from db.operations import insert_transaction
import time

def process_transaction(txn):
    #time.sleep(1)  # Simulate processing time
    print(f"CONSUMED: {txn.seq_id}")
    insert_transaction(txn)