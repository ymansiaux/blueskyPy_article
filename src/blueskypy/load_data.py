"""Data loading utilities for the blueskypy package."""

import json
from importlib.resources import files

def load_sample_posts():
    """Load sample posts from the data directory."""
    # Chemin relatif depuis le package
    data_file = files("blueskypy") / "data" / "sample_posts.json"    
    with open(data_file, "r", encoding="utf-8") as f:
        return json.load(f)    
    