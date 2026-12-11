import pytest

from durations import format_duration, parse_duration


def test_seconds():
    assert parse_duration("45s") == 45


def test_minutes():
    assert parse_duration("15m") == 900


def test_minutes_and_seconds():
    assert parse_duration("2m30s") == 150


def test_whitespace_and_case_are_ignored():
    assert parse_duration("  10M ") == 600


@pytest.mark.parametrize("text", ["", "   ", "abc", "10", "5x", "1h-2m"])
def test_invalid_text_is_rejected(text):
    with pytest.raises(ValueError):
        parse_duration(text)


def test_format_minutes_and_seconds():
    assert format_duration(150) == "2m30s"


def test_format_zero():
    assert format_duration(0) == "0s"


def test_format_negative_is_rejected():
    with pytest.raises(ValueError):
        format_duration(-1)
