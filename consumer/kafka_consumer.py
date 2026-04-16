import json
from kafka import KafkaConsumer
from db.operations import insert_transaction        # adjust to your actual db module
from data_models.transaction import Transaction


def start_consumer(bootstrap_servers: str, topic: str, group_id: str):
    consumer = KafkaConsumer(
        topic,
        bootstrap_servers=bootstrap_servers,
        group_id=group_id,
        auto_offset_reset="earliest",
        value_deserializer=lambda m: json.loads(m.decode("utf-8")),
    )

    print(f"Listening on topic: {topic}")
    for message in consumer:
        data = message.value
        txn = Transaction(**data)
        insert_transaction(txn)
        print(f"Consumed and saved: {txn}")