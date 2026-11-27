"""Tests for JSON native type conversion."""

import datetime
import decimal

import ellb.utility.json_native as json_native


def test_convert_decimal_to_int_when_integral():
    value = decimal.Decimal("42")
    native = json_native.convert_value_to_json_native_types(value)

    assert \
        native == 42, \
        "integral Decimal should become int"


def test_convert_datetime_to_iso():
    instant = datetime.datetime(2026, 1, 2, 3, 4, 5)
    native = json_native.convert_value_to_json_native_types(instant)

    assert \
        native == "2026-01-02T03:04:05", \
        "datetime should serialize to ISO string"