def get_trends(hashtag: str) -> list:
    """
    Simulates fetching trending social media posts for a given hashtag.
    Returns a list of hardcoded post objects.
    """
    # In a real app, this would call the Twitter API. Here, we fake it.
    print(f"Simulating fetch for #{hashtag}")
    return [
        {
            "id": 101,
            "source": "social",
            "username": "@CoastalWatcher",
            "text": f"Massive waves seen at Marina Beach due to the cyclone. Stay safe everyone! #{hashtag}",
            "lat": 13.0500,
            "lon": 80.2825,
        },
        {
            "id": 102,
            "source": "social",
            "username": "@FishermanRamesh",
            "text": f"Water is entering the main road near Besant Nagar. Avoid the area. #{hashtag}",
            "lat": 13.003,
            "lon": 80.269,
        },
    ]