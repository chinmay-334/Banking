from consumer.processor import process_transaction
from generator.txn_generator import TransactionGenerator

gen = TransactionGenerator()

if __name__ == "__main__":
    while True:
        txn = gen.generate_txn()
        process_transaction(txn)