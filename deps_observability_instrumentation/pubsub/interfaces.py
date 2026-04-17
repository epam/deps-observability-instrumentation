from typing import Any, Optional, Protocol

__all__ = ["Message", "MessageProducer", "MessageConsumer"]


class Message(Protocol):
    headers: dict[str, Any]

    def get_id(self) -> str:
        pass

    def get_header(self, name: str) -> Optional[str]:  # noqa: WPS615
        pass

    def set_header(self, name: str, value: str) -> None:  # noqa: WPS615
        pass


class MessageConsumer(Protocol):
    def subscribe(self, channels: set[str], handler: Any, *, queue: Optional[str] = None) -> None:
        pass


class MessageProducer(Protocol):
    def send(self, destination: str, message: Message) -> None:
        pass
