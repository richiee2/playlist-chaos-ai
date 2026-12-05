
"""Regression tests for original Playlist Chaos features."""

import unittest

from app import default_songs
from playlist_logic import (
    DEFAULT_PROFILE,
    build_playlists,
    compute_playlist_stats,
    search_songs,
    lucky_pick,
    normalize_song,
    remove_duplicate_songs,
    classify_song,
)


class TestPlaylistLogic(unittest.TestCase):

    def setUp(self):
        self.songs = default_songs()
        self.playlists = build_playlists(
            self.songs, DEFAULT_PROFILE
        )

    def test_default_song_count(self):
        self.assertEqual(len(self.songs), 22)

    def test_playlist_categories(self):
        self.assertEqual(
            set(self.playlists.keys()),
            {"Hype", "Chill", "Mixed"}
        )

    def test_playlist_distribution(self):
        self.assertEqual(len(self.playlists["Hype"]), 11)
        self.assertEqual(len(self.playlists["Chill"]), 6)
        self.assertEqual(len(self.playlists["Mixed"]), 5)

    def test_partial_artist_search(self):
        results = search_songs(
            self.playlists["Hype"],
            "THE WEEK",
            "artist"
        )
        self.assertEqual(len(results), 1)
        self.assertEqual(
            results[0]["title"], "Blinding Lights"
        )

    def test_empty_search(self):
        songs = self.playlists["Hype"]
        results = search_songs(songs, "", "artist")
        self.assertEqual(results, songs)

    def test_duplicate_removal(self):
        song = self.playlists["Hype"][0]

        duplicates = {
            "Hype": [song, dict(song)],
            "Chill": [],
            "Mixed": []
        }

        cleaned = remove_duplicate_songs(duplicates)
        self.assertEqual(len(cleaned["Hype"]), 1)

    def test_lucky_pick_hype(self):
        song = lucky_pick(self.playlists, "hype")
        self.assertIsNotNone(song)
        self.assertEqual(song["mood"], "Hype")

    def test_lucky_pick_chill(self):
        song = lucky_pick(self.playlists, "chill")
        self.assertIsNotNone(song)
        self.assertEqual(song["mood"], "Chill")

    def test_lucky_pick_mixed(self):
        song = lucky_pick(self.playlists, "mixed")
        self.assertIsNotNone(song)
        self.assertEqual(song["mood"], "Mixed")

    def test_lucky_pick_any(self):
        song = lucky_pick(self.playlists, "any")
        self.assertIsNotNone(song)
        self.assertIn(
            song["mood"], ["Hype", "Chill", "Mixed"]
        )

    def test_empty_lucky_pick(self):
        empty = {
            "Hype": [],
            "Chill": [],
            "Mixed": []
        }
        self.assertIsNone(lucky_pick(empty, "any"))

    def test_song_normalization(self):
        raw = {
            "title": "  Test Song  ",
            "artist": "  TEST ARTIST  ",
            "genre": "  ROCK  ",
            "energy": "8",
            "tags": [" PARTY ", " Guitar ", ""]
        }

        song = normalize_song(raw)

        self.assertEqual(song["title"], "Test Song")
        self.assertEqual(song["artist"], "test artist")
        self.assertEqual(song["genre"], "rock")
        self.assertEqual(song["energy"], 8)
        self.assertEqual(song["tags"], ["party", "guitar"])

    def test_invalid_energy_normalization(self):
        song = normalize_song({"energy": "invalid"})
        self.assertEqual(song["energy"], 0)

    def test_high_energy_classification(self):
        song = {
            "title": "Test Song",
            "genre": "pop",
            "energy": 9
        }
        self.assertEqual(
            classify_song(song, DEFAULT_PROFILE),
            "Hype"
        )

    def test_low_energy_classification(self):
        song = {
            "title": "Test Song",
            "genre": "ambient",
            "energy": 2
        }
        self.assertEqual(
            classify_song(song, DEFAULT_PROFILE),
            "Chill"
        )


if __name__ == "__main__":
    unittest.main()
