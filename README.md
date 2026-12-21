# AI-Based College Enquiry Chatbot

A beginner-friendly Flask + SQLite college enquiry chatbot with a browser chat interface and an admin page to manage question-and-answer information.

## Modules
1. User Interaction – chat interface.
2. Query Processing – accepts and cleans user questions.
3. AI/NLP – matches a question with the closest stored FAQ using text similarity.
4. College Information – stores FAQs in SQLite.
5. Admin – login and add/edit/delete FAQ entries.

## Run locally
1. Install Python 3.10 or later.
2. Open this folder in VS Code.
3. Create and activate a virtual environment.
4. Run `pip install -r requirements.txt`.
5. Copy `.env.example` to `.env` and change the secret and admin password. (For local testing, environment variables can also be set in the terminal.)
6. Run `python app.py`.
7. Open `http://127.0.0.1:5000`.

Default local admin credentials are `admin` / `change-me-now`. Change them before using the app beyond local testing.

## Important project note
The included NLP is a lightweight text-similarity FAQ matcher. It is a working starter model, not a separately trained deep-learning model. Replace the sample FAQ answers in `database.py` with verified information from your college. Do not publish private or unverified contact/fee information.

## GitHub
Do not upload `.env`, passwords, or the generated `college.db` file. Commit `.gitignore` as included.

## Render deployment
- Create a new Web Service from your GitHub repository.
- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn app:app`
- Add environment variables: `SECRET_KEY`, `ADMIN_USERNAME`, `ADMIN_PASSWORD`.
- If using SQLite and you need admin changes to survive redeploys/restarts, attach a persistent disk and set `DB_PATH` to a database file inside its mount path (for example `/var/data/college.db`). Confirm persistent-disk availability and pricing for your Render plan.
