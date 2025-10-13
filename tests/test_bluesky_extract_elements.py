"""Tests for bluesky_extract_elements module."""

import pytest
from src.blueskypy.bluesky_extract_elements import extract_day, extract_hour_only


class TestExtractDay:
    """Test cases for extract_day function."""

    def test_extract_day_standard_format(self):
        """Test extracting day from standard ISO format."""
        date = "2024-01-15T14:30:45Z"
        result = extract_day(date)
        assert result == "2024-01-15"

    def test_extract_day_with_milliseconds(self):
        """Test extracting day from date with milliseconds."""
        date = "2024-12-25T09:15:30.123Z"
        result = extract_day(date)
        assert result == "2024-12-25"

    def test_extract_day_different_timezone(self):
        """Test extracting day from date with different timezone."""
        date = "2024-06-10T23:59:59+02:00"
        result = extract_day(date)
        assert result == "2024-06-10"

    def test_extract_day_edge_cases(self):
        """Test edge cases for extract_day."""
        # Test with different separators
        date = "2024-01-01T00:00:00Z"
        result = extract_day(date)
        assert result == "2024-01-01"

        # Test with year-end date
        date = "2024-12-31T23:59:59Z"
        result = extract_day(date)
        assert result == "2024-12-31"


class TestExtractHourOnly:
    """Test cases for extract_hour_only function."""

    def test_extract_hour_standard_format(self):
        """Test extracting hour from standard ISO format."""
        date = "2024-01-15T14:30:45Z"
        result = extract_hour_only(date)
        assert result == "14"

    def test_extract_hour_midnight(self):
        """Test extracting hour from midnight."""
        date = "2024-01-15T00:30:45Z"
        result = extract_hour_only(date)
        assert result == "00"

    def test_extract_hour_end_of_day(self):
        """Test extracting hour from end of day."""
        date = "2024-01-15T23:59:59Z"
        result = extract_hour_only(date)
        assert result == "23"

    def test_extract_hour_with_milliseconds(self):
        """Test extracting hour from date with milliseconds."""
        date = "2024-12-25T09:15:30.123Z"
        result = extract_hour_only(date)
        assert result == "09"

    def test_extract_hour_different_timezone(self):
        """Test extracting hour from date with different timezone."""
        date = "2024-06-10T23:59:59+02:00"
        result = extract_hour_only(date)
        assert result == "23"

    def test_extract_hour_edge_cases(self):
        """Test edge cases for extract_hour_only."""
        # Test noon
        date = "2024-01-01T12:00:00Z"
        result = extract_hour_only(date)
        assert result == "12"

        # Test single digit hour
        date = "2024-01-01T05:30:00Z"
        result = extract_hour_only(date)
        assert result == "05"


class TestIntegration:
    """Integration tests for both functions."""

    def test_extract_day_and_hour_consistency(self):
        """Test that both functions work consistently on the same date."""
        date = "2024-03-15T16:45:30Z"
        day = extract_day(date)
        hour = extract_hour_only(date)

        assert day == "2024-03-15"
        assert hour == "16"

    def test_multiple_dates(self):
        """Test functions with multiple different dates."""
        dates = ["2024-01-01T00:00:00Z", "2024-06-15T12:30:45Z", "2024-12-31T23:59:59Z"]

        expected_days = ["2024-01-01", "2024-06-15", "2024-12-31"]
        expected_hours = ["00", "12", "23"]

        for date, expected_day, expected_hour in zip(
            dates, expected_days, expected_hours
        ):
            assert extract_day(date) == expected_day
            assert extract_hour_only(date) == expected_hour
