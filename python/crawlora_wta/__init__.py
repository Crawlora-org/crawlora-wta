"""Typed WTA client for the Crawlora hosted API."""

from .platform import WTAClient, AsyncWTAClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = WTAClient
AsyncClient = AsyncWTAClient
__version__ = '0.1.0'
DISPLAY_NAME = 'WTA'
PLATFORM = 'wta'
CONTRACT_REVISION = 'sha256:f9b3f408207fef7565998a582bf1566d109daacf9d3363ccf21ddf3d38b89b5c'

__all__ = [
    "WTAClient", "AsyncWTAClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
