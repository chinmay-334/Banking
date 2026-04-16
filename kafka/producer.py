import json
from kafka import KafkaProducer
from data_models.transaction import Transaction  # adjust to your actual model


def get_producer(bootstrap_servers: str) -> KafkaProducer:
    return KafkaProducer(
        bootstrap_servers=bootstrap_servers,
        value_serializer=lambda v: json.dumps(v).encode("utf-8"),
    )


def publish_transaction(producer: KafkaProducer, topic: str, transaction: Transaction):
    payload = transaction.model_dump()  # Pydantic v2; use .dict() for v1
    producer.send(topic, value=payload)
    producer.flush()