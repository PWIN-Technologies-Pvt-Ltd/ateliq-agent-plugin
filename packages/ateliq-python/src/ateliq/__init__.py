"""The official Python SDK for the Ateliq API. https://ateliq.co/docs/api/

>>> from ateliq import Ateliq
>>> Ateliq().get_pricing()  # doctest: +SKIP
"""

from ._version import __version__
from .client import (
    LIVE_URL,
    SANDBOX_URL,
    VERSION,
    Ateliq,
    AteliqError,
    DemoRequestInput,
    HttpResponse,
    Transport,
    urllib_transport,
)

__all__ = [
    "Ateliq",
    "AteliqError",
    "DemoRequestInput",
    "HttpResponse",
    "LIVE_URL",
    "SANDBOX_URL",
    "Transport",
    "VERSION",
    "__version__",
    "urllib_transport",
]
