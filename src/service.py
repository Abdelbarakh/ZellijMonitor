"""Telemetry allowlist, deterministic fixture, and aggregate statistics."""

import math
import random
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta

from src.models import AGENTS, OUTCOMES, TOOLS, Event, Pricing
from src.repository import EventRepository


@dataclass(frozen=True)
class Summary:
    count: int
    successful: int
    failed: int
    blocked: int
    input_tokens: int
    output_tokens: int
    latency_p95_ms: int
    estimated_cost_usd: float

    @property
    def success_rate(self) -> float:
        return self.successful / self.count if self.count else 0.0


def summarize(events: Sequence[Event], pricing: Pricing) -> Summary:
    ordered = sorted(e.latency_ms for e in events)
    p95 = ordered[math.ceil(0.95 * len(ordered)) - 1] if ordered else 0
    return Summary(
        count=len(events),
        successful=sum(e.outcome == "success" for e in events),
        failed=sum(e.outcome == "failure" for e in events),
        blocked=sum(e.outcome == "blocked" for e in events),
        input_tokens=sum(e.input_tokens for e in events),
        output_tokens=sum(e.output_tokens for e in events),
        latency_p95_ms=p95,
        estimated_cost_usd=sum(pricing.estimate(e) for e in events),
    )


def filter_events(events, agent=None, tool=None, outcome=None):
    return [
        e for e in events
        if (agent is None or e.agent == agent)
        and (tool is None or e.tool == tool)
        and (outcome is None or e.outcome == outcome)
    ]


def sample_events(count: int = 48, seed: int = 27) -> list[Event]:
    """Deterministic simulated calls with fixed UTC timestamps."""
    if type(count) is not int or not 0 <= count <= 1000:
        raise ValueError("Sample count must be between 0 and 1000.")
    rng = random.Random(seed)
    first = datetime(2026, 1, 1, 9, 0, tzinfo=UTC)
    return [
        Event(
            timestamp=first + timedelta(seconds=index * 17),
            agent=rng.choice(AGENTS),
            tool=rng.choice(TOOLS),
            outcome=rng.choices(OUTCOMES, weights=(82, 12, 6), k=1)[0],
            latency_ms=rng.randrange(50, 1800),
            input_tokens=rng.randrange(50, 1200),
            output_tokens=rng.randrange(15, 450),
        )
        for index in range(count)
    ]


class Monitor:
    """Orchestrates allowlisted metadata ingestion. Never executes tool calls."""

    def __init__(self, repository: EventRepository):
        self.repository = repository

    def record(self, payload: Mapping) -> Event:
        """Drop all unrecognized keys (including prompt, arguments and response)."""
        try:
            event = Event(
                timestamp=payload.get("timestamp", datetime.now(UTC)),
                agent=payload["agent"],
                tool=payload["tool"],
                outcome=payload["outcome"],
                latency_ms=payload["latency_ms"],
                input_tokens=payload["input_tokens"],
                output_tokens=payload["output_tokens"],
            )
        except KeyError as exc:
            raise ValueError("Missing required event metadata.") from exc
        self.repository.append(event)
        return event

    def load_demo(self) -> None:
        """Reset the session to a reproducible synthetic scenario."""
        self.repository.clear()
        for event in sample_events():
            self.repository.append(event)
