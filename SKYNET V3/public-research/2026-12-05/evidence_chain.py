"""Standalone public illustration of tamper-evident append-only evidence.

Not part of SKYNET's private cognitive or trusted execution systems.
"""

from dataclasses import dataclass
import hashlib
import json


def _digest(payload: dict) -> str:
    data = json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
    return hashlib.sha256(data.encode("utf-8")).hexdigest()


@dataclass(frozen=True)
class EvidenceEntry:
    index: int
    previous_digest: str
    event_digest: str
    digest: str


def append_entry(entries: tuple[EvidenceEntry, ...], event_digest: str) -> tuple[EvidenceEntry, ...]:
    """Return a new chain, without mutating the existing entries."""
    if not isinstance(entries, tuple) or not verify_chain(entries):
        raise ValueError("invalid existing chain")
    if not isinstance(event_digest, str) or len(event_digest) != 64:
        raise ValueError("event_digest must be 64 hex characters")
    try:
        int(event_digest, 16)
    except ValueError as exc:
        raise ValueError("event_digest must be hexadecimal") from exc
    index = len(entries)
    previous = entries[-1].digest if entries else "0" * 64
    payload = {"index": index, "previous_digest": previous, "event_digest": event_digest}
    entry = EvidenceEntry(index, previous, event_digest.lower(), _digest({**payload, "event_digest": event_digest.lower()}))
    return (*entries, entry)


def verify_chain(entries: tuple[EvidenceEntry, ...]) -> bool:
    """Check chain structure and digests, not authenticity of the events."""
    if not isinstance(entries, tuple):
        return False
    previous = "0" * 64
    for index, entry in enumerate(entries):
        if not isinstance(entry, EvidenceEntry):
            return False
        if type(entry.index) is not int or entry.index != index:
            return False
        if entry.previous_digest != previous:
            return False
        for value in (entry.event_digest, entry.digest):
            if not isinstance(value, str) or len(value) != 64:
                return False
            try:
                int(value, 16)
            except ValueError:
                return False
            if value != value.lower():
                return False
        expected = _digest({"index": index, "previous_digest": previous, "event_digest": entry.event_digest})
        if entry.digest != expected:
            return False
        previous = entry.digest
    return True
