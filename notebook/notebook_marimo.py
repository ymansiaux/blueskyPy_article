import marimo

__generated_with = "0.17.0"
app = marimo.App(width="medium")


@app.cell
def _():
    import blueskypy

    return


@app.cell
def _():
    from blueskypy.load_data import load_sample_posts
    from blueskypy.dataviz import plot_count_by_datetime

    return load_sample_posts, plot_count_by_datetime


@app.cell
def _(load_sample_posts, plot_count_by_datetime):
    posts = load_sample_posts()
    plt = plot_count_by_datetime(posts)
    plt.show()
    return


if __name__ == "__main__":
    app.run()
