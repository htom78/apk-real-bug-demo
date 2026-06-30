"""Tiny profile cache with an intentionally underspecified key."""

from __future__ import annotations

_CACHE: dict[str, dict[str, str]] = {}


def clear_cache() -> None:
    _CACHE.clear()


def get_profile(user_id: str, *, include_private: bool = False) -> dict[str, str]:
    if user_id in _CACHE:
        return dict(_CACHE[user_id])

    profile = {
        "user_id": user_id,
        "display_name": "Ada Lovelace",
    }
    if include_private:
        profile["email"] = "ada@example.com"
    _CACHE[user_id] = dict(profile)
    return profile
