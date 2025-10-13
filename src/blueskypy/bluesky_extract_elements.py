"""Bluesky extract elements module."""

import polars as pl


def extract_created_at(posts):
    """Extract creation dates from posts data."""
    dates = []

    for post in posts["posts"]:
        dates.append(post["record"]["createdAt"])
    return dates


def extract_day(date):
    """Extract day from date."""
    return date.split("T")[0]


def extract_hour_only(date):
    """Extract hour from date."""
    return date.split("T")[1].split(":")[0]


def extract_day_and_hour_in_polars_format(dates):
    """Extract day and hour from date and return in polars format."""
    days = [extract_day(date) for date in dates]
    hours = [extract_hour_only(date) for date in dates]
    new_dates = [f"{day}T{hour}:00:00Z" for day, hour in zip(days, hours)]
    transformed_dates = pl.Series(new_dates).str.to_datetime().rename("datetime")
    return transformed_dates
