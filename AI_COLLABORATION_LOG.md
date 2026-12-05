
# AI Collaboration Log - Playlist Chaos AI

## 1. Project Overview

Project: Playlist Chaos AI
Course: CodePath AI110
Assignment: Week 8 - Applied AI System
AI Assistant: ChatGPT

This document records the collaboration between
the developer and the AI assistant throughout
the planning, implementation, debugging, testing,
and documentation of Playlist Chaos AI.

## 2. Project Planning

### AI Contribution

ChatGPT suggested extending the original Module 1
Playlist Chaos application by integrating a natural
language music recommendation engine.

The assistant proposed using a pretrained sentence
transformer to rank songs based on semantic similarity.

### Developer Contribution

The developer proceeded with the original Playlist
Chaos project as the foundation, created a separate
public GitHub repository, configured the development
environment, and verified the original functionality.

### Decision

Use the existing application rather than developing
an entirely new project.

## 3. AI Model Selection

### AI Suggestion

Use the all-MiniLM-L6-v2 sentence transformer
for local semantic embedding generation.

### Decision: Accepted

The suggested model was selected because it supports
local inference without requiring a paid external API.

### Developer Verification

The developer installed the required dependencies,
downloaded the model, and verified that it successfully
generated 384-dimensional embeddings.

## 4. Initial Recommendation Implementation

### AI Contribution

ChatGPT assisted with developing ai_recommender.py,
including:

- Song metadata descriptions.
- Semantic embedding generation.
- Cosine similarity calculations.
- Recommendation ranking.
- Duplicate prevention.
- Input validation.
- Metadata-based explanations.

### Developer Contribution

The developer implemented the suggested code,
verified Python syntax, checked dependencies,
and executed the initial recommendation test.

## 5. Evaluation and Rejection of Initial Behavior

### Initial Approach

The original recommendation engine relied on
semantic similarity without energy filtering.

### Observed Problem

The request "Energetic music for an intense gym
workout" returned four low-energy songs among
the five recommendations.

### Testing Evidence

- Relevant recommendations: 1/5.
- Energy requirement compliance: 20%.
- Average energy: 3.00/10.
- Test status: FAILED.

### Decision: Initial Approach Rejected as Insufficient

The initial semantic-only approach did not reliably
satisfy explicit user energy preferences.

The observed failure demonstrated that AI-generated
recommendations required additional safeguards.

## 6. Guardrail Implementation

### AI Suggestion

Combine semantic similarity ranking with deterministic
energy guardrails.

The proposed energy ranges were:

- High energy: 7-10.
- Moderate energy: 4-6.
- Low energy: 1-3.

### Decision: Accepted

The hybrid approach was implemented to improve
compliance with explicit energy requirements.

### Developer Contribution

The developer added the energy intent detection
function, integrated the filtering logic, and
repeated the original recommendation test.

### Verified Results

- Relevant recommendations: 5/5.
- Energy requirement compliance: 100%.
- Average energy: 8.20/10.
- Improvement: 80 percentage points.
- Test status: PASSED.

A separate relaxing music test also achieved
100% energy requirement compliance.

## 7. Streamlit Integration

### AI Contribution

ChatGPT suggested integrating the recommendation
engine into the main Streamlit dashboard.

The proposed interface included:

- Natural language request input.
- Recommendation quantity slider.
- Recommendation generation button.
- Similarity scores.
- Song metadata explanations.
- Input warnings.
- Exception handling.

### Developer Contribution

The developer modified app.py, verified Python
syntax, launched the application, and tested
the recommendation interface in the browser.

### Debugging Experience

The previous application version continued
appearing in the browser.

The developer verified the saved source code,
saved all files, and launched the correct
application using its absolute path on port 8504.

The updated interface successfully displayed
the AI recommendation feature.

## 8. Automated Testing

### AI Contribution

ChatGPT assisted with developing automated tests
using Python's unittest framework.

### Developer Contribution

The developer created the testing files,
executed the tests, reviewed terminal outputs,
and documented the actual results.

### Verified Results

- AI recommendation tests: 14/14 passed.
- Original playlist regression tests: 15/15 passed.
- Combined automated tests: 29/29 passed.
- Final browser verification checks: 6/6 passed.
- Combined automated test execution: 0.888 seconds.

## 9. Human Oversight and Verification

The developer actively participated by:

- Creating and configuring the GitHub repository.
- Installing and verifying dependencies.
- Implementing suggested code changes.
- Executing terminal commands.
- Reviewing AI-generated recommendations.
- Identifying unsuccessful recommendation behavior.
- Retesting after guardrail implementation.
- Verifying browser functionality.
- Running automated tests.
- Recording actual testing evidence.

AI-generated suggestions were evaluated through
implementation and testing rather than assumed
to be correct.

## 10. Responsible AI Development

The collaboration emphasized:

- Transparent AI behavior.
- Human oversight.
- Input validation.
- Evidence-based debugging.
- Reliable recommendation filtering.
- Honest reporting of testing results.
- Documentation of known limitations.

Similarity scores were presented as semantic
similarity rather than guaranteed confidence.

The project does not claim that successful
automated tests establish perfect AI accuracy.

## 11. Remaining Limitations

The collaboration identified several limitations:

- Keyword guardrails may misunderstand negation.
- Semantic similarity may produce unexpected rankings.
- The default music library contains only 22 songs.
- Recommendations depend on metadata quality.
- Music preferences are subjective.
- Browser-level model outage handling has not
  been directly tested.
- Recommendations are not persisted across reruns.

These limitations provide opportunities for
future development and evaluation.

## 12. Reflection

This project demonstrates that AI assistance can
accelerate software development, but its suggestions
still require human evaluation and verification.

The initial recommendation failure demonstrated
the importance of testing AI-generated behavior
before considering a system reliable.

Combining semantic AI capabilities with deterministic
guardrails improved the tested recommendation behavior
and made the application more predictable.

The developer remained responsible for implementing,
executing, reviewing, and validating the application.

The collaboration illustrates how human judgment,
automated testing, and AI assistance can work
together to develop a more trustworthy AI system.
