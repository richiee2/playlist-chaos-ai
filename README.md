
# Playlist Chaos AI

## Project Overview

Playlist Chaos AI is an intelligent music recommendation
application developed for the CodePath AI110 Week 8
Applied AI System assignment.

This project extends the original Module 1 Playlist
Chaos application by integrating a pretrained AI model
that understands natural language music requests and
generates personalized song recommendations.

The application combines semantic similarity, deterministic
energy guardrails, transparent explanations, automated
testing, and human verification.

## Original Project Attribution

The original Playlist Chaos application was developed collaboratively with a classmate during a previous course. This repository retains the original Git commit history, which accounts for the additional contributor displayed on GitHub.

The current Applied AI Sysyem extension, including the AI recommendation functionality, energy guardrails, automated testing, model card, and updated documentation, was completed individually by me with AI assistance for the CodePath assignment.
## Project Information

- Course: CodePath AI110
- Assignment: Week 8 - Applied AI System
- Developer: Richard Bowes-Edwards
- Language: Python
- Framework: Streamlit
- AI Model: all-MiniLM-L6-v2
- Base Project: Module 1 - Playlist Chaos
- Original Repository: [Playlist Chaos Starter](https://github.com/richiee2/ai110-module1tinker-playlistchaos-starter)


## Features

### AI-Powered Features

- Natural language music recommendations.
- Semantic similarity ranking.
- Adjustable recommendation quantity.
- High, moderate, and low-energy guardrails.
- Metadata-based recommendation explanations.
- Semantic similarity scores.
- Conflicting preference detection.
- Input validation and error handling.
- Duplicate recommendation prevention.
- System logging.

### Original Playlist Features

- Hype, Chill, and Mixed playlists.
- Custom mood profiles.
- Music library management.
- Partial-match artist search.
- Playlist statistics.
- Lucky Pick recommendations.
- Listening history.
- Song metadata normalization.

## Technologies Used

- Python 3.13.1
- Streamlit
- Sentence Transformers 6.3.0
- all-MiniLM-L6-v2
- PyTorch
- Python unittest
- Git and GitHub
- Mermaid

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/richiee2/playlist-chaos-ai.git
cd playlist-chaos-ai
```

### 2. Create a Virtual Environment

```bash
python3 -m venv .venv
```

### 3. Activate the Virtual Environment

macOS or Linux:

```bash
source .venv/bin/activate
```

Windows:

```bash
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 5. Run the Application

```bash
python -m streamlit run app.py
```

Open the local URL displayed in the terminal.

The default Streamlit address is:

http://localhost:8501

If the default port is unavailable, use:

```bash
python -m streamlit run app.py --server.port 8504
```

The first AI recommendation request may require
downloading the pretrained model from Hugging Face.

No paid API key is required.

The project was developed and tested on macOS
using Python 3.13.1.

## How to Use the Application

1. Launch the Streamlit application.
2. Locate the AI Music Recommendations section.
3. Enter a natural language music request.
4. Select the desired number of recommendations.
5. Click Generate AI Recommendations.
6. Review the ranked songs, similarity scores,
   and recommendation explanations.


## Example Interactions

The following examples document observed application
behavior using the default music library and a
recommendation limit of five songs.

### Example 1 - High-Energy Workout Music

Input:

```text
Energetic music for an intense gym workout
```

Observed output:

```text
Found 5 song recommendations!

1. Uptown Funk
   Energy: 9/10
   Semantic similarity: 0.4551

2. Thunderstruck
   Energy: 9/10
   Semantic similarity: 0.4104

3. Bohemian Rhapsody
   Energy: 8/10
   Semantic similarity: 0.4097

4. Levitating
   Energy: 8/10
   Semantic similarity: 0.3856

5. Strobe
   Energy: 7/10
   Semantic similarity: 0.3549
```

Evaluation:

- Energy requirement compliance: 100%.
- Average recommended energy: 8.20/10.
- Test status: PASSED.

### Example 2 - Relaxing Music for Studying

Input:

```text
Relaxing and peaceful music for studying
```

Observed recommendation results:

```text
1. Soft Piano
   Energy: 1/10
   Semantic similarity: 0.4657

2. Lo-fi Rain
   Energy: 2/10
   Semantic similarity: 0.4306

3. Gymnopedie No.1
   Energy: 1/10
   Semantic similarity: 0.3961

4. Clair de Lune
   Energy: 2/10
   Semantic similarity: 0.3582

5. So What
   Energy: 3/10
   Semantic similarity: 0.3571
```

Evaluation:

- Energy requirement compliance: 100%.
- Average recommended energy: 1.80/10.
- Test status: PASSED.

### Example 3 - Conflicting Energy Preferences

Input:

```text
Energetic and relaxing music
```

Observed output:

```text
Conflicting energy preferences. Please clarify your music request.
```

Evaluation:

- Conflicting energy preferences detected.
- User receives a validation warning.
- Test status: PASSED.

## Reproducible Execution Evidence

The application was evaluated through terminal tests,
automated testing, and manual browser verification.

To reproduce the automated tests, run:

```bash
python -m unittest discover -s tests -v
```

Observed final terminal output:

```text
----------------------------------------------------------------------
Ran 29 tests in 0.853s

OK
```

Testing summary:

- AI recommendation tests: 14/14 passed.
- Original playlist regression tests: 15/15 passed.
- Final browser reliability checks: 6/6 passed.
- Automated test failures: 0.
- Automated test errors: 0.

Additional testing evidence and debugging records
are available in [DEBUGGING_LOG.md](DEBUGGING_LOG.md).

These examples demonstrate observed system behavior.
Similarity scores and execution times may vary
depending on software versions and hardware.


## System Architecture

The application follows a layered architecture
consisting of a presentation layer, business logic
layer, AI recommendation layer, and testing layer.

```mermaid
flowchart TD
    A[User Request] --> B[Streamlit Interface]
    B --> C[AI Recommendation Engine]
    C --> D[Input Validation]
    D --> E[Energy Guardrails]
    L[Music Library] --> M[Playlist Logic]
    M --> E
    E --> F[Sentence Transformer]
    F --> G[Cosine Similarity Ranking]
    G --> H[Ranked Recommendations]
    H --> B
    T[Automated Tests] -.-> C
    T -.-> M
    B --> V[Human Evaluation]
    V --> W[Testing Evidence]
    T --> W
```

For the complete architecture, see
[ARCHITECTURE.md](ARCHITECTURE.md).

## AI Implementation

The application uses the pretrained
all-MiniLM-L6-v2 sentence transformer model.

The model converts user requests and song
metadata descriptions into 384-dimensional
numerical embeddings.

Cosine similarity measures semantic relationships
between the request and eligible songs.

Recommendations are filtered using a default
similarity threshold of 0.20 and ranked in
descending order.

Energy guardrails improve compliance with
explicit user preferences:

| Energy preference | Allowed range |
|---|---|
| High | 7-10 |
| Moderate | 4-6 |
| Low | 1-3 |

The model performs inference locally on the CPU.
The application analyzes song metadata rather
than audio recordings.

## Reliability and Testing

The project uses Python's unittest framework
to evaluate AI functionality and preserve
original application behavior.

Run the complete automated test suite:

```bash
python -m unittest discover -s tests -v
```

Run AI recommendation tests only:

```bash
python -m unittest discover -s tests -p "test_recommender.py" -v
```

### Verified Testing Results

| Testing category | Passed | Total |
|---|---:|---:|
| AI recommendation tests | 14 | 14 |
| Original playlist regression tests | 15 | 15 |
| Combined automated tests | 29 | 29 |
| Final browser verification checks | 6 | 6 |

- Automated test pass rate: 100%.
- Failed automated tests: 0.
- Automated test errors: 0.
- Observed combined execution time: 0.888 seconds.

## Recommendation Quality Improvement

The initial semantic-only recommendation system
did not reliably satisfy explicit energy requests.

After implementing deterministic energy guardrails,
the workout recommendation test improved as follows:

| Metric | Before | After |
|---|---:|---:|
| Relevant recommendations | 1/5 | 5/5 |
| Energy compliance | 20% | 100% |
| Average energy | 3.00/10 | 8.20/10 |
| Test status | FAILED | PASSED |

Energy compliance improved by 80 percentage points
for this specific workout request.

These results do not establish universal AI accuracy.

## Project Structure


## Project Structure

```text
playlist-chaos-ai/
├── app.py
├── playlist_logic.py
├── ai_recommender.py
├── requirements.txt
├── README.md
├── ARCHITECTURE.md
├── model_card.md
├── AI_COLLABORATION_LOG.md
├── DEBUGGING_LOG.md
├── .gitignore
├── diagrams/
│   └── system_architecture.mmd
└── tests/
    ├── test_recommender.py
    └── test_playlist_logic.py
```

## Project Documentation

| Document | Description |
|---|---|
| [Architecture](ARCHITECTURE.md) | System design and data flow |
| [Mermaid Source](diagrams/system_architecture.mmd) | System architecture diagram source |
| [Model Card](model_card.md) | Model evaluation, reflections, and limitations |
| [AI Collaboration Log](AI_COLLABORATION_LOG.md) | Human and AI development decisions |
| [Debugging Log](DEBUGGING_LOG.md) | Reproducible debugging and testing evidence |


## Responsible AI and Limitations

- The default music library contains only 22 songs.
- Recommendations depend on metadata quality.
- The model does not analyze audio recordings.
- Similarity scores are not calibrated confidence scores.
- Keyword guardrails may misunderstand negation.
- Complex requests may produce unexpected results.
- Music preferences are subjective.
- Recommendations are not persisted across UI reruns.
- Initial model downloads require internet access.
- Browser-level model outage handling has not been
  directly tested.
- Automated test success does not guarantee perfect
  recommendation accuracy.

## Human and AI Collaboration

ChatGPT assisted with project planning, AI model
selection, implementation, debugging, testing,
and documentation.

The developer implemented the changes, executed
terminal commands, reviewed recommendations,
verified browser functionality, and recorded
actual testing results.

The initial semantic-only approach was found
insufficient through testing and was improved
using deterministic energy guardrails.

## Future Improvements

- Expand the music library.
- Improve natural language intent detection.
- Support negation-aware energy guardrails.
- Add user feedback mechanisms.
- Persist recommendation history.
- Evaluate a larger collection of music requests.
- Improve offline model-loading reliability.
- Explore audio-based recommendation methods.

## References

- https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- https://www.sbert.net/
- https://streamlit.io/
- https://docs.python.org/3/library/unittest.html

## Author

Richard Bowes-Edwards

CodePath AI110 - Week 8 Applied AI System

## Conclusion

Playlist Chaos AI demonstrates how artificial
intelligence can meaningfully enhance an existing
software application while incorporating reliability
guardrails, transparent explanations, automated
testing, and human oversight.
