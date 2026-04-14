from consumer.validator import validate_transaction
from db.operations import insert_transaction

def process_transaction(txn):
    print(f"CONSUMED: {txn.seq_id}")
    insert_transaction(txn)