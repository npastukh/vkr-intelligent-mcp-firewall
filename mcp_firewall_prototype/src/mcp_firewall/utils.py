from __future__ import annotations

from ipaddress import ip_address
from urllib.parse import urlparse


def flatten_values(payload: object) -> list[str]:
    if isinstance(payload, dict):
        values: list[str] = []
        for value in payload.values():
            values.extend(flatten_values(value))
        return values
    if isinstance(payload, list):
        values = []
        for item in payload:
            values.extend(flatten_values(item))
        return values
    if payload is None:
        return []
    return [str(payload)]


def is_private_host(host: str | None) -> bool:
    if not host:
        return False
    try:
        return ip_address(host).is_private
    except ValueError:
        return host in {"localhost"}


def extract_host(value: str) -> str | None:
    parsed = urlparse(value)
    return parsed.hostname
