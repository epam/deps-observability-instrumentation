from typing import Any, Protocol

__all__ = ["Adapter", "Session", "ExternalClient", "ExternalStorage"]

Response = Any


class Adapter(Protocol):
    def send(*args, **kwargs) -> Response:
        pass


class Session(Protocol):
    adapters: dict[str, Adapter]


class ExternalClient(Protocol):
    _session: Session


class ExternalStorage(Protocol):
    def upload(self, path: str, *args, **kwargs) -> str:
        pass

    def download(self, path: str) -> bytes:
        pass

    def delete(self, path: str) -> None:
        pass
