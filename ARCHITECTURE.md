
# Playlist Chaos AI - System Architecture

## 1. System Overview

Playlist Chaos AI is an intelligent music recommendation
application developed from the Module 1 Playlist Chaos project.

The system combines natural language processing, semantic
similarity, rule-based energy guardrails, and an interactive
Streamlit interface to recommend songs based on user requests.

Unlike the original application, users can describe their
music preferences using natural language and receive
AI-ranked recommendations with supporting explanations.

## 2. System Architecture Diagram

```mermaid
flowchart TD
    A[User] --> B[Streamlit Interface - app.py]
    B --> C[AI Recommendation Engine]
    C --> D[Input Validation]
    D -->|Invalid Request| E[User Warning]
    D -->|Valid Request| F[Duplicate Removal]
    L[Music Library] --> M[Playlist Logic]
    M --> F
    F --> G[Energy Intent Detection]
    G --> H[Energy Guardrails]
    H -->|No Eligible Songs| N[No Results Warning]
    H -->|Eligible Songs| I[Song Metadata Descriptions]
    I --> J[Sentence Transformer Model]
    G -->|User Query| J
    J --> K[Cosine Similarity Ranking]
    K --> O[Similarity Threshold and Top-K Selection]
    O --> P[Recommendations and Explanations]
    P --> B
    O -->|No Matches| N
    J -->|Model Failure| Q[Error Handling]
    Q --> B
    E --> B
    N --> B
    H --> R[System Logging]
    O --> R
    Q --> R
    T[Automated AI Tests] -.-> C
    U[Regression Tests] -.-> M
    B --> V[Human Evaluation]
    T --> W[Testing Evidence]
    U --> W
    V --> W
    R --> W
    W --> X[Debugging Log]
```

## 3. System Components

### Presentation Layer - app.py

The Streamlit interface provides:

- Natural language music request input.
- Adjustable recommendation quantity.
- AI-generated recommendation rankings.
- Semantic similarity scores.
- Metadata-based song explanations.
- Input warnings and error messages.
- Original playlist management features.

### Business Logic Layer - playlist_logic.py

This component manages:

- Song metadata normalization.
- Mood classification.
- Playlist construction.
- Duplicate song removal.
- Playlist statistics.
- Artist search.
- Lucky Pick functionality.

### Artificial Intelligence Layer - ai_recommender.py

This component manages:

- Natural language request validation.
- Energy intent detection.
- Rule-based energy filtering.
- Song metadata descriptions.
- Semantic embedding generation.
- Cosine similarity calculations.
- Recommendation ranking.
- Similarity threshold filtering.
- Metadata-based explanations.

### AI Model

Model: sentence-transformers/all-MiniLM-L6-v2

The pretrained model converts user requests and song
descriptions into 384-dimensional numerical embeddings.

Normalized embeddings are compared using cosine similarity
to determine semantic relationships between the user's
request and available songs.

The model executes locally on the CPU after its required
files have been downloaded.

## 4. Data Flow

1. The user enters a natural language music request.
2. Streamlit sends the request to the recommendation engine.
3. The engine validates the request.
4. Duplicate songs are removed from the candidate library.
5. Energy intent is detected using predefined keywords.
6. Eligible songs are filtered according to energy requirements.
7. Song metadata is converted into textual descriptions.
8. The AI model generates embeddings for the request and songs.
9. Cosine similarity scores are calculated.
10. Songs below the similarity threshold are excluded.
11. Remaining songs are ranked by descending similarity.
12. The requested number of recommendations is returned.
13. Streamlit displays songs, scores, and explanations.
14. The user can evaluate the recommendation quality.

## 5. Reliability and Guardrails

The application incorporates the following safeguards:

- Empty and whitespace request validation.
- Maximum request length of 500 characters.
- Conflicting energy preference detection.
- High-energy filtering between 7 and 10.
- Low-energy filtering between 1 and 3.
- Moderate-energy filtering between 4 and 6.
- Duplicate song prevention.
- Positive recommendation quantity validation.
- Default similarity threshold of 0.20.
- Empty result handling.
- Model exception handling.
- Logging of recommendation activity and failures.

## 6. Testing and Human Verification

The system was evaluated through automated tests,
manual terminal testing, and browser-based verification.

### Automated Testing Results

- AI recommendation tests: 14/14 passed.
- Original playlist regression tests: 15/15 passed.
- Combined automated tests: 29/29 passed.
- Combined automated test pass rate: 100%.
- Final browser verification checks: 6/6 passed.

### Recommendation Quality Evaluation

The original semantic-only workout recommendation
test achieved 20% energy requirement compliance.

After implementing energy guardrails, compliance
improved to 100% for the same workout request.

Average recommended energy improved from 3.00/10
to 8.20/10.

The relaxing music test also achieved 100% energy
requirement compliance, with an average recommended
energy of 1.80/10.

## 7. Architectural Decisions and Tradeoffs

### Local AI Model

A local sentence transformer was selected instead
of a paid external AI API.

Advantages:
- No per-request API charges.
- Local inference.
- Reduced external transmission of user requests.
- Reproducible model-based recommendations.

Tradeoffs:
- Initial model download is required.
- Additional software dependencies are necessary.
- CPU performance may vary across devices.

### Hybrid AI Architecture

Semantic similarity is combined with deterministic
energy guardrails to improve recommendation reliability.

Advantages:
- Better compliance with explicit energy preferences.
- Predictable filtering behavior.
- Easier debugging and automated testing.

Tradeoffs:
- Keyword detection may misunderstand negation.
- Unfamiliar synonyms may not activate guardrails.
- Complex requests may require clarification.

### Metadata-Based Recommendations

Recommendations use existing song metadata instead
of analyzing audio recordings.

This reduces computational requirements but limits
the system's understanding of musical characteristics
not represented in the available metadata.

## 8. Limitations

- The default music library contains only 22 songs.
- Recommendation quality depends on metadata accuracy.
- Similarity scores are not calibrated confidence scores.
- Energy labels may not reflect every user's preferences.
- Keyword-based guardrails have limited language understanding.
- The model does not directly analyze audio.
- Automated test success does not guarantee perfect AI accuracy.
- Browser-level model outage handling has not been directly tested.
- Recommendations are not persisted across interface reruns.

## 9. Conclusion

Playlist Chaos AI demonstrates how a pretrained AI model
can be integrated into an existing software application
while maintaining transparent architecture, reliability
guardrails, automated testing, and human verification.

The hybrid architecture balances semantic flexibility
with deterministic safeguards to produce more reliable
and explainable music recommendations.
