from db.connection import get_connection

def insert_transaction(txn):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
    INSERT INTO transactions (txn_id, from_account, to_account, amount, status, timestamp)
    VALUES (%s, %s, %s, %s, %s, %s)
""", (
    txn.txn_id,
    txn.from_account,
    txn.to_account,
    txn.amount,
    txn.status,
    txn.timestamp
))
    #print(cur.fetchone())
    conn.commit()
    cur.close()
    conn.close() # Ensure connection is closed after operation