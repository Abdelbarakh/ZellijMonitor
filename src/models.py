"""Typed, bounded telemetry. Raw prompts, responses and tool arguments are not stored."""

from dataclasses import dataclass
from datetime import datetime

AGENTS = ("Researcher", "Planner", "Reviewer")
TOOLS = ("search", "read_document", "summarize", "validate", "route_task")
OUTCOMES = ("success", "failure", "blocked")
MAX_TOKENS = 1_000_000
MAX_LATENCY_MS = 60_000


@dataclass(frozen=True, slots=True)
class Event:
    timestamp: datetime
    agent: str
    tool: str
    outcome: str
    latency_ms: int
    input_tokens: int
    output_tokens: int

    def __post_init__(self):
        if not isinstance(self.timestamp, datetime) or self.timestamp.tzinfo is None:
            raise ValueError("Timestamp must contain a timezone.")
        if self.agent not in AGENTS or self.tool not in TOOLS or self.outcome not in OUTCOMES:
            raise ValueError("Unknown metadata value.")
        for value, maximum in (
            (self.latency_ms, MAX_LATENCY_MS),
            (self.input_tokens, MAX_TOKENS),
            (self.output_tokens, MAX_TOKENS),
        ):
            if type(value) is not int or not 0 <= value <= maximum:
                raise ValueError("Numeric event fields must be bounded non-negative integers.")


@dataclass(frozen=True, slots=True)
class Pricing:
    """Illustrative USD per million tokens, never actual provider billing."""

    input_per_million: float = 0.15
    output_per_million: float = 0.60

    def __post_init__(self):
        for rate in (self.input_per_million, self.output_per_million):
            if type(rate) not in (int, float) or not 0 <= rate <= 1000:
                raise ValueError("Rates must be between 0 and 1,000 USD.")

    def estimate(self, event: Event) -> float:
        return (
            event.input_tokens * self.input_per_million
            + event.output_tokens * self.output_per_million
        ) / 1_000_000
