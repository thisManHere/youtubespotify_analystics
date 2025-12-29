from db.connection import get_conn

def load_youtube(data):
    conn = get_conn()
    cursor = conn.cursor()

    for item in data:
        cursor.execute(
            "INSERT INTO youtube_videos (youtube_video_id, title, views, likes) "
            "VALUES (%s, %s, %s, %s) "
            "ON CONFLICT (youtube_video_id) DO NOTHING;",
            (item["video_id"], item["title"], item["views"], item["likes"])
        )

    conn.commit()
    cursor.close()
    conn.close()


def load_spotify(data):
    conn = get_conn()
    cursor = conn.cursor()

    for item in data:
        cursor.execute(
            "INSERT INTO tracks (spotify_track_id, title, streams, popularity) "
            "VALUES (%s, %s, %s, %s) "
            "ON CONFLICT (spotify_track_id) DO NOTHING;",
            (item["track_id"], item["title"], item["streams"], item["popularity"])
        )

    conn.commit()
    cursor.close()
    conn.close()



