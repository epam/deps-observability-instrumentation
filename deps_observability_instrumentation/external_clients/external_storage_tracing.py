from functools import wraps
from typing import Any, Callable

from opentelemetry.trace import SpanKind, get_tracer

from ..constants import TRACER_NAME

__all__ = ["instrument_external_storage"]


def instrument_external_storage(operator: Callable[..., Any]) -> Callable[..., Any]:
    tracer = get_tracer(TRACER_NAME)
    operation = operator.__name__

    @wraps(operator)
    def _wrapper(path, *args, **kwargs) -> None:
        with tracer.start_as_current_span(
            f"Outgoing {operation} {path}",
            kind=SpanKind.CLIENT,
        ) as span:

            span.set_attribute("external_storage.operation", operation)
            span.set_attribute("external_storage.path", path)
            span.set_attribute("request.direction", "outgoing")

            return operator(path, *args, **kwargs)

    return _wrapper
