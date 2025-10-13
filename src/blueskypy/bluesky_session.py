"""Bluesky session management module."""

import os
import requests
from dotenv import load_dotenv
load_dotenv()



def create_session(
    handle=None,
    password=None,
    url="https://bsky.social/xrpc/com.atproto.server.createSession",
):
    """Create a Bluesky session and return the access JWT.

    Args:
        handle: The handle of the Bluesky account. If None, uses BLUESKY_HANDLE env var.
        password: The password of the Bluesky account. If None, uses BLUESKY_PASSWORD env var.
        url: The URL of the Bluesky API.
    Returns:
        The access JWT.
    """
    handle = handle or os.getenv("BLUESKY_HANDLE")
    password = password or os.getenv("BLUESKY_PASSWORD")

    if not handle or not password:
        raise ValueError(
            "Handle and password must be provided:\n \
            either as parameters or via BLUESKY_HANDLE \
                and BLUESKY_PASSWORD environment variables"
        )

    data = {"identifier": handle, "password": password}

    response = requests.post(url, json=data, timeout=10)
    if response.status_code == 200:
        session_data = response.json()
        print("Successfully created session")
    else:
        print(f"Error: {response.status_code}")
        return None
    return session_data["accessJwt"]


def toto():
    print("tata")
    return "tata"
