# Playlist Chaos — Week 1 Debugging Log

## Bug #1: Partial-Match Search

**Expected behavior:** Searching for a partial artist name should return matching songs regardless of capitalization.

**Actual behavior:** Searching for "the weeknd" returned Blinding Lights, but searching for "week" did not return the song.

**AI-assisted debugging hypothesis:** The substring comparison was being performed in the wrong direction.

**File:** playlist_logic.py

**Line:** 171

**Original code:** `if value and value in q:`

**Corrected code:** `if value and q in value:`

**Explanation:** The original code checked whether the entire artist name existed within the search query. Reversing the comparison allows the search query to match part of the artist's name.

**Retest results:**

- week — Passed
- the weeknd — Passed
- WEEK — Passed
- Weeknd — Passed
- queen — Passed
- que — Passed

**Conclusion:** All six retests passed. The correction successfully supports partial and case-insensitive artist searches.


## Bug #2: Incorrect Hype Ratio

**Expected behavior:** The Hype ratio should represent the proportion of songs classified as Hype compared to the total number of songs.

**Actual behavior:** The application displayed a Hype ratio of 1.00 despite having only 11 Hype songs out of 22 total songs.

**AI-assisted debugging hypothesis:** The calculation was dividing the number of Hype songs by itself instead of the total number of songs.

**File:** playlist_logic.py

**Line:** 119

**Original code:** `total = len(hype)`

**Corrected code:** `total = len(all_songs)`

**Explanation:** The original calculation only counted Hype songs in the denominator. The corrected calculation includes songs from the Hype, Chill, and Mixed playlists.

**Retest results:**

- Total songs: 22
- Hype songs: 11
- Expected Hype ratio: 0.50
- Actual Hype ratio after correction: 0.50
- Test result: Passed

**Conclusion:** The corrected calculation successfully reports the expected Hype ratio for the current playlist. Duplicate song handling will be investigated separately.

## Bug #3: Incorrect Average Energy

**Expected behavior:** The average energy should include the energy levels of songs from the Hype, Chill, and Mixed playlists.

**Actual behavior:** The application displayed an average energy of 4.05 because it only summed the energy levels of Hype songs while dividing by the total number of songs.

**AI-assisted debugging hypothesis:** The energy calculation was iterating over the wrong list of songs.

**File:** playlist_logic.py

**Original code:** `total_energy = sum(song.get("energy", 0) for song in hype)`

**Corrected code:** `total_energy = sum(song.get("energy", 0) for song in all_songs)`

**Explanation:** Replacing `hype` with `all_songs` ensures that the calculation includes energy levels from all three playlists.

**Retest results:**

- Original average energy: 4.05
- Updated average energy: 5.73
- Expected improvement: Average energy includes all playlists.
- Observed result: Average energy increased as expected.

**Conclusion:** The corrected calculation includes songs from all three playlists. Duplicate handling and independent numerical verification remain to be completed.

## Bug #4: Incorrect Unique Song Counting

**Expected behavior:** Playlist statistics should count each unique song only once, even when duplicate songs are added.

**Actual behavior:** Adding Hotel California twice increased the total song count from 22 to 24 and incorrectly affected the Hype ratio, average energy, and artist count.

**AI-assisted debugging hypothesis:** The statistics function combined all playlist entries without checking for duplicate songs.

**File:** playlist_logic.py

**Function:** compute_playlist_stats()

**Original code:** The function used `all_songs.extend(songs)` to combine playlist entries without checking for duplicates.

**Correction:** Created a `unique_playlists` dictionary and a `seen` set to identify duplicate songs using normalized titles and artists.

**Initial testing issue:** The first implementation created a collection of unique songs but continued calculating statistics using the original playlists. This was corrected by replacing the original playlist references with `unique_playlists`.

**Implementation decision:** When duplicate songs exist, the first occurrence is retained for statistical calculations. The original playlist entries are not deleted.

**Retest results:**

| Statistic | Duplicate-song test | New-song test |
|---|---:|---:|
| Total songs | 22 | 23 |
| Hype songs | 11 | 12 |
| Chill songs | 6 | 6 |
| Mixed songs | 5 | 5 |
| Hype ratio | 0.50 | 0.52 |
| Average energy | 5.73 | 5.83 |

**Test result:** Passed.

**Conclusion:** The corrected function excludes duplicate songs from statistical calculations while continuing to count genuinely new songs. This debugging process demonstrated the importance of reviewing variable references and testing AI-assisted code changes before committing them.

## Bug #5: Incorrect Lucky Pick Behavior

**Expected behavior:** Lucky Pick should select songs from the playlist chosen by the user, include all three playlists when Any is selected, and safely handle empty playlists.

**Actual behavior:** Mixed songs were excluded from Any mode, Mixed was unavailable in the dropdown, and selecting from an empty playlist caused an IndexError.

**AI-assisted debugging hypothesis:** The Lucky Pick function excluded the Mixed playlist, and the random selection function did not check whether the song list was empty.

**Files:** playlist_logic.py and app.py

**Functions:** lucky_pick(), random_choice_or_none(), and lucky_section()

**Corrections:**

- Added Mixed songs to the Any selection mode.
- Added a separate condition for Mixed-only selection.
- Added an empty-list check before random selection.
- Added Mixed to the Streamlit dropdown options.

**Retest results:**

- Any mode with only Mixed songs: Passed.
- Empty playlist returning None: Passed.
- Mixed-only terminal selection: Passed.
- Mixed dropdown availability: Passed.
- Five consecutive Mixed selections: All returned Mixed songs.

**Conclusion:** Lucky Pick now supports all three playlist categories and safely handles empty song lists. Controlled terminal testing helped identify problems that were not immediately noticeable during regular application testing.

## Bug #6: Inconsistent Input Normalization

**Expected behavior:** Song inputs should be normalized consistently by removing unnecessary spaces and converting comparison-based fields to lowercase.

**Actual behavior:** Artist and genre were normalized correctly, but tags retained uppercase letters and unnecessary spaces.

**AI-assisted debugging hypothesis:** The normalize_song() function converted string tags into a list without applying whitespace removal or lowercase conversion.

**File:** playlist_logic.py

**Function:** normalize_song()

**Corrections:**

- Removed unnecessary whitespace from tags.
- Converted all string tags to lowercase.
- Removed empty tags.
- Filtered out non-string tags.
- Preserved original song title capitalization for display purposes.

**Retest results:**

- Uppercase tags: Passed.
- Tags containing extra spaces: Passed.
- Empty tags: Passed.
- Single-string tag: Passed.
- Missing tags: Passed.
- Streamlit interface test: Passed.

**Conclusion:** The application now normalizes tags consistently without changing the other song fields. Both terminal and interface testing confirmed the correction. The effect of inconsistent tags on mood classification was not independently established.

## Code Refactoring: Playlist Statistics

**File:** playlist_logic.py

**Original function:** compute_playlist_stats()

**New helper function:** remove_duplicate_songs()

**Purpose:** Improve code readability, maintainability, and organization without changing application behavior.

**Original design:** The compute_playlist_stats() function handled both duplicate song detection and statistical calculations.

**Refactoring changes:**

- Extracted duplicate detection into a separate helper function.
- Reduced the complexity of compute_playlist_stats().
- Improved separation of responsibilities.
- Preserved the existing duplicate identification rules and first-occurrence selection.
- Preserved all existing statistical calculations.

**Testing results:**

- Original baseline terminal test: Passed.
- Empty playlist test: Passed.
- Cross-playlist duplicate test: Passed.
- Streamlit interface test: Passed.

**Before and after statistics:**

| Statistic | Before | After |
|---|---|---|
| Total songs | 22 | 22 |
| Hype songs | 11 | 11 |
| Chill songs | 6 | 6 |
| Mixed songs | 5 | 5 |
| Hype ratio | 0.50 | 0.50 |
| Average energy | 5.73 | 5.73 |

**Conclusion:** The refactoring improved code organization and reusability while preserving application behavior in all tested scenarios. No new functionality was introduced during this refactoring.


## Week 8 - AI Recommendation Quality Test 1

### Test Input
Energetic music for an intense gym workout

### Expected Behavior
The AI should prioritize songs with energy levels of 7-10.

### Actual Behavior
Only one of the five recommended songs had an energy
level of 7 or higher.

### Results
- Relevant recommendations: 1/5 (20%)
- Irrelevant recommendations: 4/5 (80%)
- Average recommended energy: 3.0/10
- Test status: FAILED

### Identified Limitation
Semantic similarity alone does not reliably enforce
the user's intended energy requirements.

### Proposed Solution
Combine AI semantic ranking with rule-based energy
guardrails to improve recommendation relevance.

### Retest Status
Pending implementation and evaluation.


## Week 8 - AI Recommendation Quality Retest 1

### Implemented Solution
Integrated keyword-based intent detection and energy
guardrails before AI semantic ranking.

### Test Input
Energetic music for an intense gym workout

### Actual Results
- Uptown Funk: Energy 9/10
- Thunderstruck: Energy 9/10
- Bohemian Rhapsody: Energy 8/10
- Levitating: Energy 8/10
- Strobe: Energy 7/10

### Evaluation
- Total recommendations: 5
- Relevant recommendations: 5/5 (100%)
- Irrelevant recommendations: 0/5 (0%)
- Average recommended energy: 8.20/10
- Relevance improvement: 80 percentage points
- Test status: PASSED

### Conclusion
Combining semantic AI ranking with rule-based energy
guardrails improved compliance with the user's energy
requirements from 20% to 100% for this test.

### Remaining Limitations
Keyword-based intent detection may struggle with
negation, ambiguous requests, and unfamiliar synonyms.
Similarity scores do not represent calibrated confidence.
Additional testing is required.


## Week 8 - AI Recommendation Quality Test 2

### Test Input
Relaxing and peaceful music for studying

### Expected Behavior
Recommend five songs with energy levels between 1 and 3.

### Actual Results
- Soft Piano: Energy 1/10, similarity 0.4657
- Lo-fi Rain: Energy 2/10, similarity 0.4306
- Gymnopedie No.1: Energy 1/10, similarity 0.3961
- Clair de Lune: Energy 2/10, similarity 0.3582
- So What: Energy 3/10, similarity 0.3571

### Evaluation
- Total recommendations: 5
- Relevant recommendations: 5/5 (100%)
- Irrelevant recommendations: 0/5 (0%)
- Average recommended energy: 1.80/10
- Test status: PASSED

### Conclusion
The hybrid recommendation system successfully enforced
the low-energy requirement while using semantic AI
similarity to rank eligible songs.

### Remaining Limitations
Energy compliance does not guarantee that every song
is suitable for studying or individual preferences.


## Week 8 - Streamlit AI Integration Test

### Objective
Verify that the AI recommendation engine functions
within the Streamlit application.

### Test Environment
- Application: Playlist Chaos AI
- Framework: Streamlit
- Local port: 8504
- Model: all-MiniLM-L6-v2

### Test Input
Energetic music for an intense gym workout

### Actual Results
- Five recommendations successfully generated.
- All five songs satisfied the energy requirements.
- Semantic similarity scores displayed correctly.
- Song metadata explanations displayed correctly.
- Browser results matched terminal results.

### Integration Issue
The original dashboard continued displaying the
previous application version. After saving all files
and launching the correct app.py using its absolute
path on port 8504, the updated interface appeared.

### Evaluation
- Energy compliance: 100%
- Average recommended energy: 8.20/10
- Test status: PASSED

### Remaining Limitations
Additional input validation, edge-case testing,
and automated regression testing are required.


## Week 8 - Automated AI Reliability Testing

### Objective
Verify the reliability, input validation, guardrails,
and recommendation behavior of the AI system.

### Testing Framework
Python unittest

### Test Command
python -m unittest discover -s tests -p "test_recommender.py" -v

### Test Results
- Total tests executed: 14
- Tests passed: 14
- Tests failed: 0
- Errors: 0
- Pass rate: 100%
- Execution time: 0.848 seconds
- Overall status: PASSED

### Verified Capabilities
- High-energy recommendations
- Low-energy recommendations
- Moderate-energy recommendations
- General semantic requests
- Empty and whitespace input validation
- Excessively long request validation
- Conflicting energy preference detection
- Duplicate song prevention
- Empty music library handling
- Similarity ranking
- Recommendation quantity limits
- Invalid recommendation quantity handling
- Model failure propagation

### Observed Warnings
Hugging Face displayed unauthenticated request
warnings and missing optional resource messages.
These did not prevent successful model execution
or automated testing.

### Conclusion
All 14 automated tests passed, demonstrating that
the AI recommendation engine satisfies the tested
functional and reliability requirements.

### Remaining Limitations
A 100% test pass rate does not establish 100% AI
accuracy. Semantic relevance requires additional
human evaluation. Browser-level error handling
and original playlist regression testing remain
to be verified.


## Week 8 - Complete Automated Regression Testing

### Objective
Verify that integrating the AI recommendation engine
has not broken the original Playlist Chaos functionality.

### Test Command
python -m unittest discover -s tests -v

### Testing Files
- tests/test_recommender.py
- tests/test_playlist_logic.py

### Test Results
- AI recommendation tests: 14/14 passed
- Original playlist regression tests: 15/15 passed
- Total tests executed: 29
- Total tests passed: 29
- Failed tests: 0
- Errors: 0
- Pass rate: 100%
- Execution time: 0.888 seconds
- Overall status: PASSED

### Original Features Verified
- Default song count
- Playlist categories and distribution
- Partial artist search
- Empty search handling
- Duplicate song removal
- Lucky Pick across all four modes
- Empty playlist handling
- Song metadata normalization
- Invalid energy normalization
- High-energy mood classification
- Low-energy mood classification

### Conclusion
The AI recommendation engine successfully integrates
with the existing application without introducing
regressions in the tested original functionality.

The combined system demonstrates reliability through
automated testing, input validation, energy guardrails,
semantic ranking, and model failure detection.

### Remaining Limitations
Passing all automated tests does not guarantee perfect
AI recommendation accuracy. Additional human evaluation,
direct statistics testing, and browser-level error
handling verification remain necessary.
