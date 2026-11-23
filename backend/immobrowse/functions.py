"""Common functions."""

from typing import Iterable

from openimmodb import Immobilie


__all__ = ["real_estates_json"]


def real_estates_json(real_estates: Iterable[Immobilie]) -> list[dict]:
    """Returns the full JSON (limited) of the real estates.

    Loads all related data in bulk via openimmodb's Immobilie.prefetch_full()
    (about 35 queries in total instead of ~65 per real estate). Falls back to
    per-record loading for openimmodb versions without prefetch_full().
    """

    if (prefetch_full := getattr(Immobilie, "prefetch_full", None)) is not None:
        real_estates = prefetch_full(real_estates)

    return [real_estate.to_json(limit=True) for real_estate in real_estates]
