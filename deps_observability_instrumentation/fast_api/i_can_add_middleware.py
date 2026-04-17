from typing import Any, Callable, Protocol, TypeVar

__all__ = ["ICanAddMiddleware"]

DecoratedCallable = TypeVar("DecoratedCallable", bound=Callable[..., Any])


class ICanAddMiddleware(Protocol):
    def middleware(self, middleware_type: str) -> Callable[[DecoratedCallable], DecoratedCallable]:
        pass
