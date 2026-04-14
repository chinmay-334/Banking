from consumer.validator import validate_transaction
from db.operations import insert_transaction

def process_transaction(txn):
    if not validate_transaction(txn):
        return

    # simple logic
    txn.status = "SUCCESS"

    insert_transaction(txn)