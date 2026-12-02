# Doodle Hush Hush: AI-Assisted Developer Recruitment

**A university team project (SRH University Heidelberg) that finds strong software developers from public Stack Overflow and GitHub profiles, shortlists them with machine learning, invites them to a timed coding challenge, and lets a hiring manager review their solutions.**

## How it works

```mermaid
flowchart LR
    A[Stack Overflow<br/>Selenium + StackExchange API] --> C[(SQLite)]
    B[GitHub API<br/>followers, repos, stars, languages] --> C
    C --> D[K-Means<br/>2 clusters as labels]
    D --> E[Random Forest<br/>shortlisting model]
    E --> F[Hiring Manager dashboard<br/>search and send invites]
    F -- email invite + credentials --> G[Candidate portal<br/>timed coding challenge]
    G -- run code --> H[JDoodle API]
    G --> I[Candidate evaluation<br/>approve / reject]
```

1. **Data collection** (`data_extraction.py`, `functions.py`): scrapes top Stack Overflow users with Selenium (reputation, badges, tags), enriches them via the StackExchange API, and collects GitHub statistics (followers, repositories, stars, top languages, forks).
2. **Model** (`model_training.py`): there are no hiring labels, so K-Means (k = 2) groups developers into clusters that serve as labels, and a Random Forest classifier is trained on them. The model is stored in the database.
3. **Shortlisting** (`candidate_selection.py`): the model scores new candidates; shortlisted candidates get login credentials.
4. **Hiring manager** (`pages/Hiring_Manager.py`): search shortlisted candidates and send email invitations.
5. **Candidate portal** (`pages/Candidate.py`): a timed coding challenge with LeetCode-style questions, an in-browser code editor (streamlit-ace) and code execution through the JDoodle API.
6. **Evaluation** (`pages/Candidate_Eval.py`): the hiring manager reviews submitted solutions and approves or rejects candidates.

## Project structure

```
code/Streamlit/
├── main_app.py              # entry point: login, role-based navigation
├── data_extraction.py       # scraping pipeline (Stack Overflow + GitHub)
├── functions.py             # Stack Overflow / GitHub scraper classes
├── model_training.py        # K-Means labelling + Random Forest
├── candidate_selection.py   # shortlisting and credential creation
├── email_sender.py          # SMTP invitations
├── qs.py                    # coding questions
├── pages/                   # Hiring_Manager, Candidate, Candidate_Eval
├── questionss/              # question statements (HTML)
└── utilities/               # SQLite connection and table definitions
presentation/                # project presentations and meeting notes
Dockerfile
requirements.txt
```

## Tech stack

Python · Streamlit · scikit-learn (K-Means, Random Forest) · Selenium · BeautifulSoup · StackExchange and GitHub APIs · SQLite · JDoodle API · SMTP · Docker

## Running it

```bash
pip install -r requirements.txt
cp .env.example .env      # add your own keys (see below)
export $(grep -v '^#' .env | sed 's/ *#.*//' | xargs)
streamlit run code/Streamlit/main_app.py
```

Or with Docker:

```bash
docker build -t doodle-hushhush .
docker run -p 8501:8501 --env-file .env doodle-hushhush
```

| Variable | Purpose |
|---|---|
| `GITHUB_TOKEN` | Optional, higher GitHub API rate limits |
| `SENDER_EMAIL`, `SENDER_APP_PASSWORD` | Account that sends invitations (Gmail app password) |
| `JDOODLE_CLIENT_ID`, `JDOODLE_CLIENT_SECRET` | Code execution API |
| `TEST_EMAILS` | Demo mode: invitations go to these inboxes instead of real candidates |

**Data:** the SQLite database is not included in the repository because it contains scraped personal data (names, emails) of real developers. Run the scraping and training pipeline (`data_extraction.py`) to build your own. The scraper needs Chrome and a matching ChromeDriver.

## Notes and limitations

- Cluster-based labels are a proxy for "strong candidate", not real hiring outcomes.
- Scraping must respect the terms of Stack Overflow and GitHub, and personal data must be handled under GDPR.
- Demo logins in the code are for local testing only.

## Team

Built as a team project at SRH University Heidelberg. Contributor: **Sandeep Sharma** ([LinkedIn](https://www.linkedin.com/in/sandeep-sharma-75b3aa14b) · [GitHub](https://github.com/Sand08)).
