# Kavach Pro

## What was fixed

- Removed Git merge-conflict markers from the project files.
- Fixed the Flask/Jinja dashboard variable error (`strong is undefined`).
- Fixed the password-check save call so it matches `database.py`.
- Fixed crack-time calculation to use entropy.
- Added the missing `/api/stats` and `/api/security-stats` endpoints.
- Added the information-page routes used by `checker.html`.
- Kept MySQL as the permanent database.
- Added automatic creation of the `kavach` database and `password_history` table.
- Cleaned the password-checker CSS and JavaScript conflict state.
- Added a safe `.env.example`; real credentials are intentionally not included.

## Windows setup

1. Open Command Prompt in this project folder.
2. Install dependencies:

   `pip install -r requirements.txt`

3. Copy `.env.example` to `.env`.
4. Open `.env` and set your MySQL password:

   `DB_PASSWORD=YOUR_MYSQL_PASSWORD`

5. Optional: add your Gemini API key:

   `GEMINI_API_KEY=YOUR_GEMINI_API_KEY`

6. Start the application:

   `python app.py`

7. Open:

   `http://127.0.0.1:5000/`

The first startup creates the MySQL database `kavach` and the `password_history` table if they do not already exist.

## Important

MySQL Server must be running before `python app.py`.

The actual `.env` file and local database are not included in this ZIP so that credentials are not distributed accidentally.
