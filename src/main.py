from etl.youtube_fetch import get_youtube_data
from etl.spotify_fetch import get_spotify_data
from etl.transform import transform_youtube, transform_spotify
from etl.load import load_youtube, load_spotify

def run_etl():
    print("ETL processing...")

    try:
        yt_raw = get_youtube_data()
        sp_raw = get_spotify_data()
        print("Data extracted")
    except Exception as e:
        print("Error! Extraction went wrong: ", e)
        return

    try:
        yt_clean = transform_youtube(yt_raw)
        sp_clean = transform_spotify(sp_raw)
        print("Data transformed")
    except Exception as e:
        print("Error! Transformer went wrong: ", e)
        return

    try:
        load_youtube(yt_clean)
        load_spotify(sp_clean)
        print("Data loaded into database")
    except Exception as e:
        print("Error! Loading went wrong: ", e)
        return

    print("ETL completed successfully!")

if __name__ == "__main__":
    run_etl()
