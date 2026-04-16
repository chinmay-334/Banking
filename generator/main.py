import json
from kafka import KafkaProducer
from generator.txn_generator import TransactionGenerator

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8"),
)

gen = TransactionGenerator()

if __name__ == "__main__":
    while True:
        txn = gen.generate_txn()
        producer.send("bank_transactions", value=txn.model_dump(mode="json"))  # or .dict() if Pydantic v1
        producer.flush()
        print(f"Published: {txn}")