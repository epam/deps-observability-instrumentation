from typing import Any, Awaitable, Callable, Optional

from opentelemetry.context import Context
from opentelemetry.trace import SpanKind, get_tracer
from opentelemetry.trace.propagation.tracecontext import TraceContextTextMapPropagator

from ..constants import TRACE_ID_HEADER, TRACER_NAME

__all__ = ["instrument_request"]

Request = Any
Response = Any


def _extract_trace_context(request: Request) -> Optional[Context]:
    carrier = {"traceparent": traceparent} if (traceparent := request.headers.get(TRACE_ID_HEADER)) else None

    return TraceContextTextMapPropagator().extract(carrier) if carrier else None


async def instrument_request(request: Request, call_next: Callable[[Request], Awaitable[Response]]) -> Response:
    tracer = get_tracer(TRACER_NAME)

    with tracer.start_as_current_span(
        f"Incoming {request.method} {request.url.path}",
        kind=SpanKind.SERVER,
        context=_extract_trace_context(request=request),
    ) as span:
        span.set_attribute("http.request.method", request.method)
        span.set_attribute("url.full", str(request.url))
        span.set_attribute("url.path", request.url.path)
        span.set_attribute("request.direction", "incoming")

        response = await call_next(request)

        span.set_attribute("http.response.status_code", response.status_code)

    return response
