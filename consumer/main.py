import json
from kafka import KafkaConsumer
from consumer.processor import process_transaction
from data_models.transaction import Transaction

if __name__ == "__main__":
    consumer = KafkaConsumer(
        "bank_transactions",
        bootstrap_servers="localhost:9092",
        group_id="bank_consumer_group",
        auto_offset_reset="earliest",
        value_deserializer=lambda m: json.loads(m.decode("utf-8")),
    )
    print("Consumer listening on: bank_transactions")
    for message in consumer:
        txn = Transaction(**message.value)
        process_transaction(txn)
        print(f"Processed: {txn}")