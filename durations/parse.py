"""Convert between duration strings ("2h15m", "90s") and whole seconds."""

import re

_PART = re.compile(r"(\d+)([hms])")

SECONDS_PER_MINUTE = 60
SECONDS_PER_HOUR = 60 * SECONDS_PER_MINUTE

_UNIT_SECONDS = {
    "h": SECONDS_PER_MINUTE,
    "m": SECONDS_PER_MINUTE,
    "s": 1,
}


def parse_duration(text: str) -> int:
    """Return the number of seconds in a duration such as "1h30m", "45m" or "10s".

    Raises ValueError when the text is empty or holds anything but <number><unit> parts.
    """
    cleaned = text.strip().lower()
    if not cleaned:
        raise ValueError("empty duration")
    parts = _PART.findall(cleaned)
    if "".join(number + unit for number, unit in parts) != cleaned:
        raise ValueError(f"not a duration: {text!r}")
    return sum(int(number) * _UNIT_SECONDS[unit] for number, unit in parts)


def format_duration(seconds: int) -> str:
    """Return the shortest string for a number of seconds, for example 5400 -> "1h30m"."""
    if seconds < 0:
        raise ValueError("negative duration")
    if seconds == 0:
        return "0s"
    hours, rest = divmod(seconds, SECONDS_PER_HOUR)
    minutes, secs = divmod(rest, SECONDS_PER_MINUTE)
    out = ""
    if hours:
        out += f"{hours}h"
    if minutes:
        out += f"{minutes}m"
    if secs:
        out += f"{secs}s"
    return out
