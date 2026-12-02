# MechStudy

MechStudy is a Streamlit learning platform with worked mechanical-engineering examples, subject quizzes, MySQL-backed questions, and a Pint unit converter. If the database is unavailable, the quizzes use the bundled question set in `data/quiz_questions.json`.

## Run locally

1. Install Python 3.10 or later.
2. Install the dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

3. Configure `.streamlit/secrets.toml` with a MySQL URL:

   ```toml
   [connections.mysql]
   url = "mysql+mysqldb://USER:PASSWORD@HOST:3306/DATABASE"
   ```

   Do not commit this file. It is ignored by Git. Load the schema and sample questions with `data/quiz_seed.sql` in your MySQL database.
4. Start the app:

   ```powershell
   streamlit run streamlit_app.py
   ```

## Deploy to Streamlit Community Cloud

1. Push the project to a public GitHub repository.
2. Open [share.streamlit.io](https://share.streamlit.io/) and create an app from that repository.
3. Set the entry file to `streamlit_app.py`.
4. In the app's **Settings → Secrets**, paste the `connections.mysql` TOML configuration above, using your database credentials.
5. Deploy the app.

The database must be reachable from Streamlit Community Cloud. The bundled quiz data still works when no MySQL connection is configured.

## Adding a subject

Create a Python page in `pages/` and call `render_subject_page` from `core.subject_page` with the subject name and a list of example dictionaries. Add its questions to `data/quiz_questions.json` and `data/quiz_seed.sql`, then register it with `st.Page` in `streamlit_app.py`.
