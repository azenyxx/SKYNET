"""Standalone public demonstration; not the SKYNET private planning engine."""
from dataclasses import dataclass
from typing import Mapping


@dataclass(frozen=True)
class Operation:
    duration: int
    resource: str
    demand: int = 1
    predecessors: tuple[str, ...] = ()


def validate_schedule(
    operations: Mapping[str, Operation],
    starts: Mapping[str, int],
    capacities: Mapping[str, int],
    horizon: int,
) -> tuple[bool, tuple[str, ...]]:
    """Check a fully specified, non-preemptive, integer-time schedule.

    Returns (valid, errors). Validation does not construct or optimize a plan.
    """
    errors: list[str] = []
    if type(horizon) is not int or horizon < 0:
        return False, ("invalid horizon",)
    if set(starts) != set(operations):
        errors.append("schedule must include every operation exactly once")
    for res, cap in capacities.items():
        if type(cap) is not int or cap < 0:
            errors.append(f"invalid capacity: {res}")
    for name, op in operations.items():
        if type(op.duration) is not int or op.duration < 0:
            errors.append(f"invalid duration: {name}")
            continue
        if type(op.demand) is not int or op.demand < 0:
            errors.append(f"invalid demand: {name}")
        if op.resource not in capacities:
            errors.append(f"unknown resource: {name}")
        start = starts.get(name)
        if type(start) is not int or start < 0:
            errors.append(f"invalid start: {name}")
            continue
        if start + op.duration > horizon:
            errors.append(f"horizon exceeded: {name}")
        for predecessor in op.predecessors:
            if predecessor not in operations:
                errors.append(f"unknown predecessor: {name}")
            elif type(starts.get(predecessor)) is int:
                previous = operations[predecessor]
                if type(previous.duration) is int and start < starts[predecessor] + previous.duration:
                    errors.append(f"precedence violation: {name}")
    # Check capacity at each interval boundary rather than iterating over time.
    boundaries = {0, horizon}
    for name, op in operations.items():
        start = starts.get(name)
        if type(start) is int and type(op.duration) is int and start >= 0 and op.duration >= 0:
            boundaries.add(start)
            boundaries.add(start + op.duration)
    ordered = sorted(boundaries)
    for left, right in zip(ordered, ordered[1:]):
        if right <= left:
            continue
        for res, cap in capacities.items():
            if type(cap) is not int or cap < 0:
                continue
            load = sum(
                op.demand for name, op in operations.items()
                if op.resource == res
                and type(op.demand) is int and op.demand >= 0
                and type(op.duration) is int and op.duration >= 0
                and type(starts.get(name)) is int
                and starts[name] <= left < starts[name] + op.duration
            )
            if load > cap:
                errors.append(f"capacity exceeded: {res} at t={left}")
    return not errors, tuple(dict.fromkeys(errors))
