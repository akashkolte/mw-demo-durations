import pytest

from durations import parse_duration


def test_hours():
    assert parse_duration("2h") == 7200


def test_hours_and_minutes():
    assert parse_duration("1h30m") == 5400


def test_hours_minutes_and_seconds():
    assert parse_duration("1h1m1s") == 3661
