from .i_can_add_middleware import ICanAddMiddleware
from .tracing_middleware import instrument_request

__all__ = ["instrument_fast_api"]


def instrument_fast_api(app: ICanAddMiddleware) -> None:
    app.middleware("http")(instrument_request)
