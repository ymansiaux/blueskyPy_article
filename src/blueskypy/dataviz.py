"""Dataviz module."""

import plotnine as p9
from blueskypy.bluesky_extract_elements import (
    extract_created_at,
    extract_day_and_hour_in_polars_format,
)


def plot_count_by_datetime(posts):
    """Plot count by datetime."""
    posts_dates = extract_created_at(posts)
    dates = extract_day_and_hour_in_polars_format(posts_dates)
    count_by_datetime = dates.value_counts().sort("datetime")

    return (
        p9.ggplot(count_by_datetime.to_pandas())
        + p9.geom_line(p9.aes(x="datetime", y="count"))
        + p9.theme_minimal()
        + p9.theme(axis_text_x=p9.element_text(angle=90))
        + p9.labs(x="Datetime", y="Count")
        + p9.scale_x_datetime(date_labels="%Y-%m-%d %H", date_breaks="1 hour")
    )
