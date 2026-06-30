"""Tiny profile cache with an intentionally underspecified key."""

from __future__ import annotations

_CACHE: dict[tuple[str, bool], dict[str, str]] = {}


def clear_cache() -> None:
    _CACHE.clear()


def get_profile(user_id: str, *, include_private: bool = False) -> dict[str, str]:
    cache_key = (user_id, include_private)
    if cache_key in _CACHE:
        return dict(_CACHE[cache_key])

    profile = {
        "user_id": user_id,
        "display_name": "Ada Lovelace",
    }
    if include_private:
        profile["email"] = "ada@example.com"
    _CACHE[cache_key] = dict(profile)
    return profile
