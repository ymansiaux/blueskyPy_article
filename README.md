This package proposes to interact with the Bluesky API.

Dependences management is performed with uv.

A few functions are provided to help you get started:

- `create_session`: Create a session to the Bluesky api.
- `get_posts`: Get posts from Bluesky.
- `load_sample_posts`: Load sample posts from the Bluesky api.
- `plot_count_by_datetime`: Plot the count of posts by datetime.

To be able to run functions making requests on the API you must set 2 environment variables:

- BLUESKY_HANDLE: your bluesky username
- BLUESKY_PASSWORD: your bluesky password

```python
from blueskypy.bluesky_session import create_session
token = create_session()
print(token)
```

```python
from blueskypy.bluesky_get_post import get_posts
posts = get_posts(keyword="bluesky")
print(posts)
```


If you want to use the sample posts, you can use the `load_sample_posts` function:

```python
from blueskypy.load_data import load_sample_posts
from blueskypy.dataviz import plot_count_by_datetime
posts = load_sample_posts()
plot_count_by_datetime(posts)

