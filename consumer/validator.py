def validate_transaction(txn):
    if txn.amount <= 0:
        return False
    return True