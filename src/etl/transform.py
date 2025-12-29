def transform_youtube(data):
    clnd = []

    for item in data:
        clnd_item = {}

        clnd_item["video_id"] = str(item.get("video_id", "")).strip()
        clnd_item["title"] = str(item.get("title", "")).strip()
        clnd_item["channel"] = str(item.get("channel", "")).strip()

        clnd_item["views"] = int(item.get("views", 0) or 0)
        clnd_item["likes"] = int(item.get("likes", 0) or 0)

        clnd.append(clnd_item)

    return clnd


def transform_spotify(data):
    clnd = []

    for item in data:
        clnd_item = {}

        clnd_item["track_id"] = str(item.get("track_id", "")).strip()
        clnd_item["title"] = str(item.get("title", "")).strip()
        clnd_item["artist"] = str(item.get("artist", "")).strip()

        clnd_item["streams"] = int(item.get("streams", 0) or 0)
        clnd_item["popularity"] = int(item.get("popularity", 0) or 0)

        clnd.append(clnd_item)

    return clnd


