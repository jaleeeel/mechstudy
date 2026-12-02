import json
from pathlib import Path
from typing import Any

import streamlit as st


QUESTION_FIELDS = (
    "id",
    "subject",
    "question_text",
    "option_a",
    "option_b",
    "option_c",
    "option_d",
    "correct_option",
    "explanation",
)
FALLBACK_PATH = Path(__file__).resolve().parent.parent / "data" / "quiz_questions.json"


@st.cache_data(ttl=600, show_spinner=False)
def _read_fallback_questions() -> list[dict[str, Any]]:
    with FALLBACK_PATH.open(encoding="utf-8") as question_file:
        questions = json.load(question_file)
    if not isinstance(questions, list):
        raise ValueError("The bundled quiz data must be a JSON list.")
    return questions


@st.cache_data(ttl=600, show_spinner=False)
def _read_database_questions(subject: str) -> list[dict[str, Any]]:
    connection = st.connection("mysql", type="sql")
    columns = ", ".join(QUESTION_FIELDS)
    result = connection.query(
        f"SELECT {columns} FROM quiz_questions WHERE subject = :subject ORDER BY id",
        params={"subject": subject},
        ttl=600,
    )
    return result.to_dict(orient="records")


def load_questions(subject: str) -> tuple[list[dict[str, Any]], str | None]:
    """Load a subject quiz from MySQL, with a bundled-data fallback."""
    try:
        database_questions = _read_database_questions(subject)
        if database_questions:
            return database_questions, None
        database_message = f"No MySQL quiz questions were found for {subject}."
    except Exception as error:
        database_message = (
            f"MySQL quiz loading failed ({type(error).__name__}). "
            "Check the connection settings, database availability, and table schema."
        )

    try:
        fallback_questions = _read_fallback_questions()
    except (OSError, json.JSONDecodeError, ValueError) as error:
        return [], f"{database_message} Bundled quiz data could not be loaded: {error}"

    questions = [question for question in fallback_questions if question.get("subject") == subject]
    return questions, database_message
