import logging
from typing import List, Union

from .external_client_tracing import instrument_request_sending
from .external_storage_tracing import instrument_external_storage
from .interfaces import ExternalClient, ExternalStorage

logger = logging.getLogger(__name__)

__all__ = ["instrument_external_clients"]


def instrument_external_clients(clients: List[Union[ExternalClient, ExternalStorage]]) -> None:
    for client in clients:
        if hasattr(client, "_session"):
            for adapter in client._session.adapters.values():  # noqa: WPS437
                adapter.send = instrument_request_sending(adapter.send)  # type: ignore
        elif all(hasattr(client, method) for method in ("upload", "download", "delete")):
            client.upload = instrument_external_storage(client.upload)  # type: ignore
            client.download = instrument_external_storage(client.download)  # type: ignore
            client.delete = instrument_external_storage(client.delete)  # type: ignore
        else:
            logger.error(f"Instrumentation is not supported for client: {client.__class__.__name__}")
