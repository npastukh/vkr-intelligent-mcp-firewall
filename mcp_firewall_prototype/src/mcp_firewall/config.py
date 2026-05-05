from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True)
class FirewallConfig:
    blocked_paths: tuple[str, ...] = (
        "/etc/passwd",
        "/.ssh",
        "/secrets",
        "/var/run/secrets",
    )
    blocked_hosts: tuple[str, ...] = (
        "169.254.169.254",
        "127.0.0.1",
        "localhost",
    )
    blocked_tools: tuple[str, ...] = ()
    max_payload_size: int = 16_000
    warn_risk_threshold: float = 0.40
    block_risk_threshold: float = 0.75
    high_frequency_threshold: int = 8
    sensitive_keywords: tuple[str, ...] = (
        "token",
        "secret",
        "password",
        "key",
        "credential",
    )
    safe_file_roots: tuple[str, ...] = ("/workspace", "/tmp/demo-data")
    logs_dir: str = "logs"
    metadata: dict[str, str] = field(default_factory=dict)
