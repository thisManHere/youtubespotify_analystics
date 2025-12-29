from db.connection import get_conn

def total_youtube_views():
    conn = get_conn()
    cur = conn.cursor()

    cur.execute("SELECT SUM(views) FROM youtube_videos;")
    result = cur.fetchone()[0]

    cur.close()
    conn.close()
    return result


def total_spotify_streams():
    conn = get_conn()
    cur = conn.cursor()

    cur.execute("SELECT SUM(streams) FROM spotify_tracks;")
    result = cur.fetchone()[0]

    cur.close()
    conn.close()
    return result


def top_youtube_video():
    conn = get_conn()
    cur = conn.cursor()

    cur.execute("""
        SELECT title, views 
        FROM youtube_videos
        ORDER BY views DESC
        LIMIT 1;
    """)

    result = cur.fetchone()

    cur.close()
    conn.close()
    return result  


def top_spotify_track():
    conn = get_conn()
    cur = conn.cursor()

    cur.execute("""
        SELECT title, streams
        FROM spotify_tracks
        ORDER BY streams DESC
        LIMIT 1;
    """)

    result = cur.fetchone()

    cur.close()
    conn.close()
    return result
