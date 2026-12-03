"""Standalone public demonstration, not SKYNET private code."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Completed:
    name: str
    start: int
    end: int

def validate_history(old, new):
    """Completed operations cannot be removed or rewritten."""
    for history in (old, new):
        seen = set()
        for item in history:
            if not isinstance(item, Completed) or not isinstance(item.name, str) or not item.name:
                raise ValueError("invalid operation")
            if type(item.start) is not int or type(item.end) is not int or item.start < 0 or item.end <= item.start:
                raise ValueError("invalid time")
            if item.name in seen:
                raise ValueError("duplicate operation")
            seen.add(item.name)
    new_by_name = {item.name: item for item in new}
    if any(new_by_name.get(item.name) != item for item in old):
        raise ValueError("completed operation modified or deleted")
    return True
