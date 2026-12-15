"""Starter tests for the weather module.

These tests deliberately cover only ordinary examples. They show how pytest works,
but they are not a sufficient test suite for the specification in SPECIFICATION.md.
"""
import pytest

from weather import (
    average_temperature,
    filter_by_temperature,
    hottest_measurement,
    parse_measurement,
    parse_time,
)

@pytest.mark.parametrize("zahl, erwartet", [("14:21",861),("00:00",0),("23:59",1439)])
def test_parse_time_regular_time(zahl, erwartet):
    assert parse_time(zahl) == erwartet

def test_value_error_bei_ungueltig():
    with pytest.raises(ValueError):
        parse_time("25:00")

def test_2_value_error_bei_ungueltig():
    with pytest.raises(ValueError):
        parse_time("00:60")

def test_3_value_error_bei_ungueltig():
    with pytest.raises(ValueError):
        parse_time("test")

def test_4_value_error_bei_ungueltig():
    with pytest.raises(ValueError):
        parse_time("2015")

def test_parse_time_regular_time():
    assert parse_time("9:00") == 540



def test_parse_measurement_regular_line():
    assert parse_measurement("Köln;14:21;21.7") == ("Köln", 861, 21.7)

def test_5_error_bei_ungueltig():
    with pytest.raises(NameError):
        parse_measurement(Köln324234234234)

def test_6_error_bei_ungueltig():
    with pytest.raises(ValueError):
        parse_measurement("Köln142121.7")

def test_2_parse_measurement_regular_line():
    assert parse_measurement(" Köln ; 14:21 ; 21.7 ") == ("Köln", 861, 21.7)

def test_3_parse_measurement_regular_line():
    assert parse_measurement("Köln;14:21;-21.7") == ("Köln", 861, -21.7)

def test_62_error_bei_ungueltig():
    with pytest.raises(ValueError):
        parse_measurement("Köln;25:67;21.7")

def test_filter_by_temperature_regular_values():
    measurements = [
        ("Köln", 600, 10.0),
        ("Düsseldorf", 720, 18.5),
        ("Bonn", 900, 25.0),
    ]

    assert filter_by_temperature(measurements, 15.0, 20.0) == [
        ("Düsseldorf", 720, 18.5)
    ]

def test_2_filter_by_temperature_regular_values():
    measurements = [
        ("Köln", 600, 10.0),
        ("Düsseldorf", 720, 18.5),
        ("Düsseldorf", 720, 18.5),
        ("Bonn", 900, 25.0),
    ]

    assert filter_by_temperature(measurements, 15.0, 20.0) == [
        ("Düsseldorf", 720, 18.5), ("Düsseldorf", 720, 18.5)
    ]

def test_8_error_bei_ungueltig():
    with pytest.raises(ValueError):
        measurements = [
                ("Köln", 600, 10.0),
                ("Düsseldorf", 720, 18.5),
                ("Düsseldorf", 720, 18.5),
                ("Bonn", 900, 25.0),
            ]
        filter_by_temperature(measurements, 20.0, 15.0)
    

def test_average_temperature_regular_values():
    measurements = [
        ("Köln", 600, 10.0),
        ("Köln", 720, 20.0),
    ]

    assert average_temperature(measurements, "Köln") == 15.0

def test_2_average_temperature_regular_values():
    measurements = [
        ("Köln", 600, 10.0),
        ("köln", 720, 20.0),
    ]

    assert average_temperature(measurements, "Köln") == 10.0    

def test_10_error_bei_ungueltig():
    with pytest.raises(IndexError):
        measurements = [
                ("Köln", 600, ),
                ("Köln", 720, ),
            ]
        average_temperature(measurements, "Köln")

def test_11_error_bei_ungueltig():
    with pytest.raises(ValueError):
        measurements = [
                ("Köln", 600, 10.0),
                ("Köln", 720, 10.0),
            ]
        average_temperature(measurements, "Düsseldorf")


def test_hottest_measurement_with_unique_maximum():
    measurements = [
        ("Köln", 600, 10.0),
        ("Düsseldorf", 720, 25.0),
        ("Bonn", 900, 20.0),
    ]

    assert hottest_measurement(measurements) == ("Düsseldorf", 720, 25.0)

def test_2_hottest_measurement_with_unique_maximum():
    measurements = [
        ("Köln", 600, 10.0),
        ("Düsseldorf", 720, 25.0),
        ("Düsseldorf", 700, 25.0),
        ("Bonn", 900, 20.0),
    ]

    assert hottest_measurement(measurements) == ("Düsseldorf", 700, 25.0)


def test_3_hottest_measurement_with_unique_maximum():
    measurements = [
        ("Köln", 600, 10.0),
        ("Düsseldorf", 720, 25.0),
        ("Düsseldorf", 720, 25.0),
        ("Bonn", 900, 20.0),
    ]

    assert hottest_measurement(measurements) == ("Düsseldorf", 720, 25.0)

def test_11_error_bei_ungueltig():
        with pytest.raises(ValueError):
            measurements = []
            hottest_measurement(measurements)