# aa-olympics-data-engineering-project

# Olympic Performance Pipeline

An automated ETL pipeline (PySpark, Databricks, Delta Lake) that answers:
**What countries perform best at the Olympics, and why?**

## Questions
1. Does hosting the Games produce a measurable "host bump" in medals?
2. Which countries over- or under-perform relative to GDP or population?
3. How do Summer and Winter Games differ in participation, geographic spread, and medal concentration?
4. Do certain countries perform better at Summer or Winter Games, and does climate correlate with that?
5. Which countries have improved the most in a given sport?

## Architecture
Medallion architecture: Bronze (raw) → Silver (cleaned) → Gold (analytics-ready).

## Tech stack
PySpark, Databricks (Workflows, job clusters), Delta Lake, Kaggle datasets, GitHub.

## Repo structure
- `src/` pipeline code (ingestion, transformations, quality checks)
- `notebooks/` thin orchestration and analysis notebooks
- `tests/` unit tests
- `workflows/` Databricks job definitions
- `docs/` design notes and data dictionary

## Setup
1. Prerequisites: Make sure the following programs are installed: Python 3.xx, Git, VS Code, Databricks workspace, Kaggle account
2. Clone and create a virtual environment
    - git clone <repo-url>
    - cd <repo-name>
    - python -m venv .venv
    - source .venv\Scripts\activate
3. Install dependencies: pip install -r requirements.txt
4. Configure credentials (Do not commit them):
    - _Kaggle API Token (where to put it? Ex: ~/.kaggle/kaggle.json)_
    - _.env file, .env.example, list var names_
5. Connect to Databricks
    - _replace with how to link the repo through Git folders (Repos) in the workspace, and which cluster or job configuration to use_
6. Run pytest
    - _replace with pytest, so a new person can confirm their setup works._
7. Run pipeline
    - _replace with how to trigger it, whether that's running the Workflow in Databricks or running the notebooks in order._

## Contributing
- Never commit directly to `main`; use a feature branch and open a pull request.
- Branch names: `feature/...`, `fix/...`, `docs/...`
- Never commit credentials (Kaggle, Databricks).
- Add clear, short commit messages
- Always pull from main before committing or starting new work

## Team
- _Allen Le_
- _An Le_