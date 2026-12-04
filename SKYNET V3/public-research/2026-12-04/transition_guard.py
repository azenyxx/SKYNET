"""Standalone public example: validate monotonic planning observations.

This module is independent of SKYNET's private research implementation.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Observation:
    sequence: int
    time: int
    completed: tuple[str, ...] = ()


def validate_transition(previous: Observation, current: Observation) -> bool:
    """Reject rewound time/sequence or changes to completed-operation history."""
    for observation in (previous, current):
        if not isinstance(observation, Observation):
            raise ValueError("observation type")
        if type(observation.sequence) is not int or observation.sequence < 0:
            raise ValueError("invalid sequence")
        if type(observation.time) is not int or observation.time < 0:
            raise ValueError("invalid time")
        if type(observation.completed) is not tuple:
            raise ValueError("completed must be a tuple")
        if any(type(name) is not str or not name for name in observation.completed):
            raise ValueError("invalid completed entry")
        if len(set(observation.completed)) != len(observation.completed):
            raise ValueError("duplicate completed entry")
    if current.sequence != previous.sequence + 1:
        raise ValueError("sequence must increment by one")
    if current.time < previous.time:
        raise ValueError("time cannot move backwards")
    if current.completed[:len(previous.completed)] != previous.completed:
        raise ValueError("completed history cannot be rewritten")
    return True
