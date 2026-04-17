from .interfaces import MessageConsumer, MessageProducer
from .message_consumer_tracing import instrument_message_consuming
from .message_producer_tracing import instrument_message_sending

__all__ = ["instrument_messaging"]


def instrument_messaging(producer: MessageProducer, consumer: MessageConsumer) -> None:
    producer.send = instrument_message_sending(producer.send)  # type: ignore
    consumer.subscribe = instrument_message_consuming(consumer.subscribe)  # type: ignore
