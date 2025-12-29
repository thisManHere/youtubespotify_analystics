
CREATE TABLE artists (
    artist_id SERIAL PRIMARY KEY,
    spotify_artist_id VARCHAR(50) UNIQUE,
    name VARCHAR(100) NOT NULL,
    genre VARCHAR(50)
);


CREATE TABLE tracks (
    track_id SERIAL PRIMARY KEY,
    spotify_track_id VARCHAR(50) UNIQUE,
    artist_id INT REFERENCES artists(artist_id),
    title VARCHAR(100) NOT NULL,
    duration INT,
    streams INT DEFAULT 0,
    popularity INT DEFAULT 0
);

CREATE TABLE plays (
    play_id SERIAL PRIMARY KEY,
    track_id INT REFERENCES tracks(track_id) ON DELETE CASCADE,
    played_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE youtube_channels (
    channel_id SERIAL PRIMARY KEY,
    channel_name VARCHAR(100) NOT NULL
);

CREATE TABLE youtube_videos (
    video_id SERIAL PRIMARY KEY,
    youtube_video_id VARCHAR(50) UNIQUE,
    title VARCHAR(200),
    channel_id INT REFERENCES youtube_channels(channel_id) ON DELETE CASCADE,
    views INT DEFAULT 0,
    likes INT DEFAULT 0
);


