import os

from .exporter_type import *

if (type_ := ExporterType(os.getenv("EXPORTER_TYPE"))) == ExporterType.AZURE:
    from .azure_exporter import AzureExportersFactory as ExportersFactory
elif type_ == ExporterType.OTLP:
    from .otlp_exporter import OTLPExportersFactory as ExportersFactory  # type: ignore
else:
    raise ValueError(f"Unsupported EXPORTER_TYPE: {type_}")


__all__ = ["ExportersFactory"] + exporter_type.__all__
