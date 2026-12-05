
"""Automated reliability tests for the AI recommender."""

import unittest
from unittest.mock import patch

from app import default_songs
from playlist_logic import build_playlists, DEFAULT_PROFILE
from ai_recommender import recommend_songs


class TestAIRecommender(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.playlists = build_playlists(
            default_songs(), DEFAULT_PROFILE
        )

    def test_high_energy(self):
        results = recommend_songs(
            "Energetic music for a gym workout",
            self.playlists
        )
        self.assertEqual(len(results), 5)
        for result in results:
            self.assertTrue(
                7 <= result["song"]["energy"] <= 10
            )

    def test_low_energy(self):
        results = recommend_songs(
            "Relaxing and peaceful music",
            self.playlists
        )
        self.assertEqual(len(results), 5)
        for result in results:
            self.assertTrue(
                1 <= result["song"]["energy"] <= 3
            )

    def test_moderate_energy(self):
        results = recommend_songs(
            "Music with moderate energy",
            self.playlists
        )
        self.assertGreater(len(results), 0)
        for result in results:
            self.assertTrue(
                4 <= result["song"]["energy"] <= 6
            )

    def test_general_request(self):
        results = recommend_songs(
            "Jazz music with trumpet",
            self.playlists
        )
        self.assertGreater(len(results), 0)

    def test_empty_query(self):
        with self.assertRaises(ValueError):
            recommend_songs("", self.playlists)

    def test_whitespace_query(self):
        with self.assertRaises(ValueError):
            recommend_songs("   ", self.playlists)

    def test_long_query(self):
        with self.assertRaises(ValueError):
            recommend_songs("a" * 501, self.playlists)

    def test_conflicting_preferences(self):
        with self.assertRaises(ValueError):
            recommend_songs(
                "Energetic and relaxing music",
                self.playlists
            )

    def test_empty_library(self):
        empty = {
            "Hype": [],
            "Chill": [],
            "Mixed": []
        }
        results = recommend_songs("Jazz music", empty)
        self.assertEqual(results, [])

    def test_similarity_ranking(self):
        results = recommend_songs(
            "Rock music with guitar",
            self.playlists
        )
        self.assertGreater(len(results), 0)
        scores = [r["similarity"] for r in results]
        self.assertEqual(
            scores, sorted(scores, reverse=True)
        )

    def test_recommendation_limit(self):
        results = recommend_songs(
            "Energetic workout music",
            self.playlists,
            top_k=3
        )
        self.assertEqual(len(results), 3)

    def test_invalid_recommendation_limit(self):
        with self.assertRaises(ValueError):
            recommend_songs(
                "Rock music",
                self.playlists,
                top_k=0
            )

    def test_duplicate_prevention(self):
        song = self.playlists["Hype"][0]
        duplicates = {
            "Hype": [song, dict(song)],
            "Chill": [],
            "Mixed": []
        }

        results = recommend_songs(
            "Energetic music",
            duplicates,
            min_similarity=0.0
        )

        self.assertEqual(len(results), 1)

    def test_model_failure(self):
        with patch(
            "ai_recommender.load_model",
            side_effect=RuntimeError("Model unavailable")
        ):
            with self.assertRaises(RuntimeError):
                recommend_songs(
                    "Rock music",
                    self.playlists
                )


if __name__ == "__main__":
    unittest.main()
