#!/usr/bin/env python3

class Song:
    """A song, with class-level stats about every song created."""

    count = 0
    genres = []
    artists = []
    genre_count = {}
    artists_count = {}
    # Singular name used by the tests; kept in step with artists_count
    artist_count = {}

    def __init__(self, name, artist, genre):
        self.name = name
        self.artist = artist
        self.genre = genre
        # Each class method triggers when a new song is created
        Song.add_song_to_count()
        Song.add_to_genres(genre)
        Song.add_to_artists(artist)
        Song.add_to_genre_count(genre)
        Song.add_to_artists_count(artist)

    @classmethod
    def add_song_to_count(cls):
        cls.count += 1

    @classmethod
    def add_to_genres(cls, genre):
        # Keep genres unique
        if genre not in cls.genres:
            cls.genres.append(genre)

    @classmethod
    def add_to_artists(cls, artist):
        # Keep artists unique
        if artist not in cls.artists:
            cls.artists.append(artist)

    @classmethod
    def add_to_genre_count(cls, genre):
        cls.genre_count[genre] = cls.genre_count.get(genre, 0) + 1

    @classmethod
    def add_to_artists_count(cls, artist):
        # Update both names so either one reflects the count
        cls.artists_count[artist] = cls.artists_count.get(artist, 0) + 1
        cls.artist_count[artist] = cls.artist_count.get(artist, 0) + 1

    add_to_artist_count = add_to_artists_count
