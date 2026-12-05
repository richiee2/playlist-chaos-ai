
# Model Card - Playlist Chaos AI

## 1. Model Overview

- Application: Playlist Chaos AI
- Model: sentence-transformers/all-MiniLM-L6-v2
- Model type: Pretrained sentence transformer
- Embedding dimensions: 384
- Framework: Sentence Transformers
- Library version: 6.3.0
- Execution environment: Local CPU
- Programming language: Python 3.13.1
- User interface: Streamlit
- Recommendation method: Semantic similarity
  combined with rule-based energy guardrails.

## 2. Model Purpose

The purpose of the AI model is to interpret natural
language music requests and recommend relevant songs
from an existing music library.

The model improves the original Playlist Chaos
application by allowing users to describe their
preferences instead of relying exclusively on
traditional search and mood categories.

## 3. Intended Use

The application is intended for:

- Personalized music discovery.
- Workout playlist recommendations.
- Relaxation and studying recommendations.
- Mood-based music selection.
- Natural language music searches.
- Educational demonstrations of applied AI.

The application is not intended for medical,
psychological, or other high-stakes decisions.

## 4. Model Inputs and Outputs

### Inputs

The system accepts:

- Natural language music requests.
- Requested recommendation quantity.
- Song titles.
- Artist names.
- Music genres.
- Energy ratings.
- Mood classifications.
- Descriptive song tags.

### Outputs

The system produces:

- Ranked song recommendations.
- Song titles and artist names.
- Semantic similarity scores.
- Metadata-based recommendation explanations.
- Validation warnings when appropriate.

## 5. Model Selection

The all-MiniLM-L6-v2 model was selected because
it provides semantic text embeddings without
requiring a paid external AI API.

The model is suitable for a small music library
and can perform inference locally on a CPU.

The model is pretrained and was not fine-tuned
or retrained during this project.

## 6. Recommendation Method

The recommendation engine converts user requests
and song metadata descriptions into normalized
numerical embeddings.

Cosine similarity is used to measure semantic
relationships between the request and each song.

Songs are ranked by descending similarity, and
results below the default similarity threshold
of 0.20 are excluded.

Rule-based energy guardrails are applied before
semantic ranking when explicit energy preferences
are detected.

## 7. Evaluation Results

### Initial Workout Recommendation Test

Request:
Energetic music for an intense gym workout

Results:
- Total recommendations: 5
- Relevant recommendations: 1/5
- Energy requirement compliance: 20%
- Average recommended energy: 3.00/10
- Status: FAILED

### Improved Workout Recommendation Test

After implementing energy guardrails:

- Total recommendations: 5
- Relevant recommendations: 5/5
- Energy requirement compliance: 100%
- Average recommended energy: 8.20/10
- Improvement: 80 percentage points
- Status: PASSED

### Relaxing Music Recommendation Test

Request:
Relaxing and peaceful music for studying

Results:
- Total recommendations: 5
- Relevant recommendations: 5/5
- Energy requirement compliance: 100%
- Average recommended energy: 1.80/10
- Status: PASSED

### Automated Testing

- AI recommendation tests: 14/14 passed
- Original playlist regression tests: 15/15 passed
- Combined automated tests: 29/29 passed
- Automated test pass rate: 100%
- Combined execution time: 0.888 seconds
- Final browser verification checks: 6/6 passed

These results demonstrate successful behavior under
the tested conditions, not universal AI accuracy.

## 8. Reliability and Safety Guardrails

The application includes:

- Empty request validation.
- Whitespace request validation.
- Maximum input length of 500 characters.
- Conflicting energy preference detection.
- High-energy filtering between 7 and 10.
- Low-energy filtering between 1 and 3.
- Moderate-energy filtering between 4 and 6.
- Duplicate song prevention.
- Recommendation quantity validation.
- Similarity threshold filtering.
- Empty result handling.
- Model exception handling.
- System logging.
- Automated regression testing.

## 9. Bias and Fairness Considerations

The default music library contains only 22 songs
and represents a limited selection of genres,
artists, and musical styles.

Recommendations may favor songs with more detailed
metadata or descriptions that closely resemble
the language used in a request.

The pretrained model may also reflect biases
present in its original training data.

Music preferences are subjective and can vary
across individuals, cultures, and communities.

Expanding the music library and conducting more
diverse human evaluations could improve coverage
and recommendation quality.

## 10. Privacy Considerations

Recommendation inference is performed locally
rather than through an external paid AI API.

The initial model download requires communication
with Hugging Face. Model-loading operations may
also make external resource checks.

The recommendation engine does not intentionally
log raw user music requests.

Users should avoid entering sensitive personal
information into the recommendation interface.

## 11. Known Limitations

- The default music library contains only 22 songs.
- The model analyzes metadata rather than audio.
- Recommendation quality depends on metadata accuracy.
- Similarity scores are not calibrated confidence scores.
- Keyword guardrails may misunderstand negation.
- Unfamiliar synonyms may not activate energy filters.
- Complex requests may produce unexpected results.
- The initial model download requires internet access.
- Model performance may vary across hardware.
- Recommendations are not persisted across UI reruns.
- Browser-level model outage handling has not been
  directly tested.
- Broader semantic accuracy has not been established.

## 12. Human and AI Collaboration

ChatGPT assisted with architecture planning,
recommendation engine implementation, debugging,
guardrail suggestions, automated test development,
and technical documentation.

The developer implemented the changes, executed
terminal commands, reviewed recommendation results,
tested the Streamlit interface, and verified
the automated testing outcomes.

The initial semantic-only recommendation approach
was found insufficient after producing only 20%
energy requirement compliance on the workout test.

A hybrid approach combining semantic ranking
with deterministic energy guardrails was then
implemented and successfully evaluated.

Human review remains necessary because music
recommendation relevance is subjective.

## 13. Future Improvements

Potential future improvements include:

- Expanding the music library.
- Supporting more genres and cultural preferences.
- Improving natural language intent detection.
- Adding negation-aware guardrails.
- Incorporating user feedback.
- Persisting recommendation history.
- Evaluating recommendations across more requests.
- Improving offline model-loading reliability.
- Supporting audio-based music analysis.

## 14. Model References

Pretrained model:
https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2

Sentence Transformers:
https://www.sbert.net/

Streamlit:
https://streamlit.io/

## 15. Conclusion

Playlist Chaos AI demonstrates the practical
integration of a pretrained AI model into an
existing software application.

The combination of semantic recommendations,
deterministic guardrails, automated testing,
transparent explanations, and human evaluation
supports a more trustworthy AI application.
