CREATE TABLE IF NOT EXISTS transactions (
    txn_id TEXT PRIMARY KEY,
    from_account TEXT,
    to_account TEXT,
    amount FLOAT,
    status TEXT,
    timestamp TIMESTAMP
);