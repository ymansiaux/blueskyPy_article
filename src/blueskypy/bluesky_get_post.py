"""Bluesky get post module."""

import requests
from blueskypy.bluesky_session import create_session


def get_posts(
    keyword,
    cursor=None,
    sort="latest",
    since=None,
    until=None,
    limit=100,
    search_url="https://bsky.social/xrpc/app.bsky.feed.searchPosts",
):
    """Get posts from Bluesky.

    Args:
        keyword: The keyword to search for.
        cursor: The cursor to use for pagination.
        sort: The sort order to use for the posts.
        since: The since date to use for the posts.
        until: The until date to use for the posts.
        limit: The limit of posts to return.
        search_url: The URL to use for the search.
    Returns:
        The posts.
    """
    access_jwt = create_session()
    params = {
        "q": keyword,
        "sort": sort,
        "since": since,
        "until": until,
        "cursor": cursor,
        "limit": limit,
    }

    response = requests.get(
        url=search_url,
        params=params,
        headers={"Authorization": f"Bearer {access_jwt}"},
        timeout=30,
    )
    print(response.json())
    if response.status_code == 200:
        posts = response.json()
        print("Successfully got posts")
    else:
        print(f"Error: {response.status_code}")
        return None
    return posts
