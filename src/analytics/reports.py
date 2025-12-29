from analytics.kpis import (
    total_youtube_views,
    total_spotify_streams,
    top_youtube_video,
    top_spotify_track,
)

def print_report():
    yt_total = total_youtube_views()
    sp_total = total_spotify_streams()
    yt_top = top_youtube_video()
    sp_top = top_spotify_track()

    print("\n DATA WAREHOUSE REPORT ")
    print(f"Total YouTube Views: {yt_total}")
    print(f"Total Spotify Streams: {sp_total}")

    print("\nTop YouTube Video:")
    print(f"   Title: {yt_top[0]}")
    print(f"   Views: {yt_top[1]}")

    print("\nTop Spotify Track:")
    print(f"   Title: {sp_top[0]}")
    print(f"   Streams: {sp_top[1]}")

    print("\n")

def save_report(filename="report.txt"):
    yt_total = total_youtube_views()
    sp_total = total_spotify_streams()
    yt_top = top_youtube_video()
    sp_top = top_spotify_track()

    with open(filename, "w") as f:
        f.write(" DATA WAREHOUSE REPORT \n")
        f.write(f"Total YouTube Views: {yt_total}\n")
        f.write(f"Total Spotify Streams: {sp_total}\n\n")
        f.write(f"Top YouTube Video: {yt_top[0]} ({yt_top[1]} views)\n")
        f.write(f"Top Spotify Track: {sp_top[0]} ({sp_top[1]} streams)\n")
        f.write("\n")

    print(f"Report saved to {filename}")
