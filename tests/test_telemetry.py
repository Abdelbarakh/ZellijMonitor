from dataclasses import replace
from datetime import UTC, datetime

import pytest

from src.models import Event, Pricing
from src.repository import EventRepository
from src.service import Monitor, filter_events, sample_events, summarize


@pytest.fixture
def payload():
    return {
        "timestamp": datetime(2026, 1, 1, tzinfo=UTC),
        "agent": "Planner",
        "tool": "search",
        "outcome": "success",
        "latency_ms": 150,
        "input_tokens": 400,
        "output_tokens": 100,
    }


def test_default_sample_is_reproducible():
    assert sample_events() == sample_events()
    assert len(sample_events()) == 48
    assert {e.outcome for e in sample_events()} == {"success", "failure", "blocked"}


def test_monitor_drops_untrusted_payload_and_isolation(payload):
    left, right = EventRepository(), EventRepository()
    Monitor(left).record({**payload, "prompt": "MY_SECRET", "arguments": "PRIVATE", "api_key": "KEY"})
    assert len(left.list()) == 1
    assert right.list() == []
    assert "MY_SECRET" not in repr(left.list())
    assert "PRIVATE" not in repr(left.list())
    assert "KEY" not in repr(left.list())


@pytest.mark.parametrize("key,value", [
    ("agent", "unknown"),
    ("agent", "'; DROP TABLE events; --"),
    ("tool", "shell"),
    ("outcome", "unknown"),
    ("latency_ms", -1),
    ("latency_ms", 60001),
    ("input_tokens", 1000001),
    ("output_tokens", True),
    ("timestamp", datetime(2026, 1, 1)),
])
def test_bad_event_rejected_without_write(payload, key, value):
    repository = EventRepository()
    with pytest.raises(ValueError):
        Monitor(repository).record({**payload, key: value})
    assert repository.list() == []


def test_missing_metadata_rejected(payload):
    del payload["agent"]
    with pytest.raises(ValueError):
        Monitor(EventRepository()).record(payload)


def test_capacity_evicts_old_events(payload):
    repo = EventRepository(capacity=2)
    monitor = Monitor(repo)
    for latency in range(3):
        monitor.record({**payload, "latency_ms": latency})
    assert [event.latency_ms for event in repo.list()] == [2, 1]
    repo.clear()
    assert repo.list() == []


def test_summary_filter_and_cost(payload):
    event = Event(**payload)
    failed = replace(event, outcome="failure", latency_ms=300)
    blocked = replace(event, outcome="blocked", latency_ms=450)
    result = summarize([event, failed, blocked], Pricing(1, 2))
    assert result.count == 3
    assert result.success_rate == pytest.approx(1/3)
    assert result.latency_p95_ms == 450
    assert result.input_tokens == 1200
    assert result.output_tokens == 300
    assert result.estimated_cost_usd == pytest.approx(0.0018)
    assert filter_events([event, failed], outcome="failure") == [failed]


def test_empty_summary():
    summary = summarize([], Pricing())
    assert summary.latency_p95_ms == 0
    assert summary.success_rate == 0
    assert summary.estimated_cost_usd == 0


@pytest.mark.parametrize("bad_rate", [-1, float("nan"), float("inf"), 1001, True])
def test_bad_pricing(bad_rate):
    with pytest.raises(ValueError):
        Pricing(bad_rate, 0)
