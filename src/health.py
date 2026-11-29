"""Minimal health helpers for the probe service."""


def healthy() -> bool:
    """Return True when the service considers itself healthy."""
    return True


def status_line() -> str:
    """Return a one-line human-readable status string."""
    return "ok" if healthy() else "degraded"
