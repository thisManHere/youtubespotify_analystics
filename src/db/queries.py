from db.connection import get_conn

def get_all_youtube_videos():
    """Return every YouTube video in the database."""
    conn = get_conn()
    cur = conn.cursor()

    cur.execute("SELECT * FROM youtube_videos;")
    result = cur.fetchall()

    cur.close()
    conn.close()
    return result


def insert_youtube_video(video_id, title, channel_id, views, likes):
    """Insert a new YouTube video into the database."""
    conn = get_conn()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO youtube_videos (youtube_video_id, title, channel_id, views, likes) VALUES (%s, %s, %s, %s, %s)",
        (video_id, title, channel_id, views, likes)
    )
    conn.commit()

    cur.close()
    conn.close()


def get_all_spotify_tracks():
    """Return all Spotify tracks from the database."""
    conn = get_conn()
    cur = conn.cursor()

    cur.execute("SELECT * FROM tracks;")
    result = cur.fetchall()

    cur.close()
    conn.close()
    return result


def insert_spotify_track(track_id, title, artist_id, streams, popularity):
    """Insert a new Spotify track."""
    conn = get_conn()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO tracks (spotify_track_id, title, artist_id, streams, popularity) VALUES (%s, %s, %s, %s, %s)",
        (track_id, title, artist_id, streams, popularity)
    )
    conn.commit()

    cur.close()
    conn.close()
