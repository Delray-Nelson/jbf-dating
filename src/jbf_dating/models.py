"""Data models for JBF Dating banter threads, preferences, and match states."""

from dataclasses import dataclass, field


@dataclass
class BanterThread:
    thread_id: str
    match_id: str
    retention_policy: str = "ephemeral-30d"
    turns: list[str] = field(default_factory=list)
