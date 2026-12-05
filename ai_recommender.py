
"""AI-powered music recommendations using semantic similarity."""

from functools import lru_cache
import logging
import re

from sentence_transformers import SentenceTransformer
from playlist_logic import remove_duplicate_songs

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

logger = logging.getLogger(__name__)


@lru_cache(maxsize=1)
def load_model():
    """Load and reuse the pretrained AI model."""
    return SentenceTransformer(MODEL_NAME, device="cpu")


def describe_song(song):
    """Convert song metadata into a natural-language description."""
    energy = song.get("energy", 0)

    if energy >= 7:
        energy_label = "high energy, energetic, upbeat"
    elif energy <= 3:
        energy_label = "low energy, calm, relaxing"
    else:
        energy_label = "moderate energy"

    tags = ", ".join(song.get("tags", []))

    return (
        f"Song: {song.get('title', '')}. "
        f"Artist: {song.get('artist', '')}. "
        f"Genre: {song.get('genre', '')}. "
        f"Mood: {song.get('mood', '')}. "
        f"Energy: {energy}/10, {energy_label}. "
        f"Tags: {tags}."
    )


def detect_energy_intent(query):
    """Detect energy requirements from the user's request."""

    words = set(re.findall(r"\b\w+\b", query.lower()))

    high_energy = {
        "workout", "gym", "energetic", "intense",
        "hype", "upbeat", "running", "party"
    }

    low_energy = {
        "relax", "relaxing", "calm", "calming",
        "sleep", "sleeping", "peaceful", "chill"
    }

    moderate_energy = {
        "moderate", "medium"
    }

    matches = []

    if words & high_energy:
        matches.append((7, 10))

    if words & low_energy:
        matches.append((1, 3))

    if words & moderate_energy:
        matches.append((4, 6))

    if len(matches) > 1:
        raise ValueError(
            "Conflicting energy preferences. "
            "Please clarify your music request."
        )

    if matches:
        return matches[0]

    return None


def recommend_songs(query, playlists, top_k=5, min_similarity=0.20):
    """Rank songs according to their similarity to a user request."""

    if not isinstance(query, str) or not query.strip():
        raise ValueError("Please enter a music request.")

    query = query.strip()

    if len(query) > 500:
        raise ValueError("Please keep your request under 501 characters.")

    if not isinstance(top_k, int) or top_k < 1:
        raise ValueError("The number of recommendations must be positive.")

    if not 0 <= min_similarity <= 1:
        raise ValueError("Invalid similarity threshold.")

    unique_playlists = remove_duplicate_songs(playlists)

    songs = [
        song
        for playlist in unique_playlists.values()
        for song in playlist
    ]


    # Apply energy guardrails before AI ranking.
    energy_range = detect_energy_intent(query)

    if energy_range is not None:
        minimum, maximum = energy_range

        songs = [
            song for song in songs
            if minimum <= song.get("energy", 0) <= maximum
        ]

        logger.info(
            "Energy guardrail applied: %d-%d",
            minimum,
            maximum
        )

    if not songs:
        return []

    descriptions = [describe_song(song) for song in songs]

    model = load_model()

    embeddings = model.encode(
        [query] + descriptions,
        normalize_embeddings=True
    )

    query_embedding = embeddings[0]
    song_embeddings = embeddings[1:]

    # Normalized dot products calculate cosine similarity.
    scores = song_embeddings @ query_embedding

    recommendations = []

    for song, score in zip(songs, scores):
        score = float(score)

        if score >= min_similarity:
            recommendations.append({
                "song": dict(song),
                "similarity": score,
                "explanation": (
                    f"Genre: {song.get('genre', '')}; "
                    f"mood: {song.get('mood', '')}; "
                    f"energy: {song.get('energy', 0)}/10; "
                    f"tags: {', '.join(song.get('tags', []))}."
                )
            })

    recommendations.sort(
        key=lambda item: item["similarity"],
        reverse=True
    )

    logger.info(
        "Recommendation completed: %d candidates, %d matches",
        len(songs),
        len(recommendations)
    )

    return recommendations[:top_k]
