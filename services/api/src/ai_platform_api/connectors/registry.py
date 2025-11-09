from __future__ import annotations

from typing import Literal

from .base import ATSConnector
from .bullhorn import BullhornConnector
from .greenhouse import GreenhouseConnector
from .lever import LeverConnector

ConnectorSlug = Literal["greenhouse", "lever", "bullhorn"]


def build_connector(slug: ConnectorSlug, api_key: str) -> ATSConnector:
    if slug == "greenhouse":
        return GreenhouseConnector(api_key)
    if slug == "lever":
        return LeverConnector(api_key)
    if slug == "bullhorn":
        return BullhornConnector(api_key)
    raise ValueError(f"Unsupported connector: {slug}")
