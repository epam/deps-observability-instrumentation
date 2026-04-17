from enum import Enum

__all__ = ["ExporterType"]


class ExporterType(Enum):
    AZURE = "azure"
    OTLP = "otlp"
