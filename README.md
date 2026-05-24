# Talent Compass – AI Recruiter Agent

**AI Marathon 2026 – APU Hackathon**  
Team: Winnie Fly

## Overview

Talent Compass is an intelligent agent that helps recruiters find the right candidates and proactively redirects misfits to alternative roles. Built for the **Intelligent Recruiter** challenge.

## Key Features

- **Fit Score Analysis** – Semantic matching between job description and candidate resumes.
- **Strengths & Weaknesses** – LLM-generated analysis for each candidate.
- **Proactive Redirection** – Suggests alternative job titles for low-fit candidates (catalog + LLM hybrid).
- **Persistent Memory** – Stores past searches in SQLite to improve future recommendations.
- **Mock LinkedIn Integration** – Demonstrates future real OAuth flow (roadmap).
- **Modern UI** – Clean dashboard inspired by X-Cap.

## Tech Stack

- Python 3.10+
- Streamlit (UI)
- Morpheus AI (LLM API, OpenAI-compatible)
- Sentence Transformers (embeddings)
- SQLite (memory)
- Plotly, Pandas

## Setup & Run Locally

1. Clone the repository:

        git clone https://github.com/Fanghuowang/Talent-Compass.git
        cd Talent-Compass

2. Create and activate a virtual environment:

        python -m venv venv
        source venv/bin/activate   # On Windows: .\venv\Scripts\activate

3. Install dependencies:

        pip install -r requirements.txt

4. Create a `.env` file with your Morpheus API key:

        MORPHEUS_API_KEY=your_key_here
        MORPHEUS_BASE_URL=https://api.mor.org/api/v1

5. Run the app:

        streamlit run app.py

## Deployment

The app is deployed on **Streamlit Community Cloud** and accessible at:  
`https://talent-compass.streamlit.app`

## Hackathon Submission

- **Pitch Deck** – Included in repository (`/pitch_deck.pdf`)
- **Video Demo** – [Watch here](your_video_link)
- **Source Code** – This repository

## Agent Workflow

1. Recruiter inputs a job description.
2. Uploads PDF resumes or pastes mock LinkedIn URLs.
3. Agent calls embedding model for similarity scoring.
4. LLM generates strengths/weaknesses per candidate.
5. Low-fit candidates receive alternative role suggestions via catalog matching or LLM.
6. Results displayed in dashboard with fit scores, analysis, and email draft generation.
7. All data stored in SQLite for future recall.

## Future Roadmap

- Real LinkedIn OAuth integration (live profile fetching)
- Automated application workflows
- Bulk candidate processing (CSV export)

## License

MIT License – see `LICENSE` file.

## Contact

Team Winnie Fly – AI Marathon 2026