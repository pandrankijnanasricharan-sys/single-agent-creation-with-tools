"""Current date/time tool with IANA timezone support."""
from datetime import datetime
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from config import DEFAULT_TIMEZONE


def get_current_datetime(timezone_name: str = DEFAULT_TIMEZONE) -> str:
    """Get the current date and time in a requested timezone.

    Args:
        timezone_name: IANA timezone such as 'Asia/Kolkata', 'Europe/London',
            or 'America/New_York'. Defaults to the configured project timezone.
    """
    try:
        now = datetime.now(ZoneInfo(timezone_name))
        return (
            f"Current date and time: {now.strftime('%A, %d %B %Y, %I:%M:%S %p')} "
            f"({timezone_name}, UTC{now.strftime('%z')})."
        )
    except (ZoneInfoNotFoundError, ValueError):
        return (
            f"Error: '{timezone_name}' is not a recognized IANA timezone. "
            "Try a value such as 'Asia/Kolkata' or 'Europe/London'."
        )
