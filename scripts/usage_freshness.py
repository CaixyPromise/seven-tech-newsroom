"""Validation rules for the manually verified OpenRouter public daily ranking."""
import datetime as dt

UTC = dt.timezone.utc


def _as_date(value, field):
    try:
        return dt.date.fromisoformat(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"OpenRouter {field} must be an ISO date") from exc


def _as_datetime(value, field):
    try:
        parsed = dt.datetime.fromisoformat(value.replace("Z", "+00:00"))
    except (TypeError, ValueError, AttributeError) as exc:
        raise ValueError(f"OpenRouter {field} must be an ISO timestamp") from exc
    if parsed.tzinfo is None:
        raise ValueError(f"OpenRouter {field} must include a timezone")
    return parsed.astimezone(UTC)


def validate_usage_freshness(usage, now=None, allow_stale_source=False):
    """Validate ranking provenance/window, requiring a fresh source date by default."""
    now = now or dt.datetime.now(UTC)
    if now.tzinfo is None:
        raise ValueError("Freshness check time must include a timezone")
    now = now.astimezone(UTC)
    expected = now.date() - dt.timedelta(days=1)
    actual = _as_date(usage.get("source_as_of"), "source_as_of")
    if actual > now.date():
        raise ValueError(f"OpenRouter source_as_of is in the future: {actual} > {now.date()}")
    if actual < expected and not allow_stale_source:
        raise ValueError(
            f"OpenRouter daily usage is stale: source_as_of={actual}; "
            f"expected at least {expected} UTC"
        )

    observed = _as_datetime(usage.get("observed_at"), "observed_at")
    if observed > now + dt.timedelta(minutes=5):
        raise ValueError(f"OpenRouter observed_at is in the future: {observed.isoformat()}")

    start = _as_datetime(usage.get("period_start"), "period_start")
    end = _as_datetime(usage.get("period_end"), "period_end")
    if end - start != dt.timedelta(hours=24):
        raise ValueError("OpenRouter Today ranking period must cover 24 complete hours")
    expected_end = observed.replace(minute=0, second=0, microsecond=0)
    if end != expected_end:
        raise ValueError(
            f"OpenRouter period must end at the start of the observed hour: "
            f"expected {expected_end.isoformat()}, got {end.isoformat()}"
        )

    rows = usage.get("rows")
    if not isinstance(rows, list) or not rows:
        raise ValueError("OpenRouter daily usage must contain ranked rows")
    ranks = [row.get("rank") for row in rows]
    if ranks != list(range(1, len(rows) + 1)):
        raise ValueError("OpenRouter daily usage ranks must be consecutive, starting at 1")
    if any(not row.get("name") or not isinstance(row.get("tokens_trillion"), (int, float))
           or row["tokens_trillion"] < 0 for row in rows):
        raise ValueError("OpenRouter daily usage rows need a name and non-negative token amount")
    if any(a["tokens_trillion"] < b["tokens_trillion"] for a, b in zip(rows, rows[1:])):
        raise ValueError("OpenRouter daily usage rows are not sorted by token amount")
