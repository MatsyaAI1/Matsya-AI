import streamlit as st
import sqlite3

# Website settings
st.set_page_config(
    page_title="Matsya AI",
    page_icon="🐟",
    layout="wide"
)

# Database connection
conn = sqlite3.connect("matsya_knowledge.db")
cursor = conn.cursor()

# Create knowledge database
cursor.execute("""
CREATE TABLE IF NOT EXISTS knowledge (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    question TEXT,
    answer TEXT,
    category TEXT,
    language TEXT,
    source TEXT,
    verified INTEGER
)
""")
conn.commit()

# Website heading
st.title("🐟 Matsya AI")
st.subheader("Multilingual Fisheries Knowledge and Expert Advisory System")

st.write(
    "Build a scientifically verified fisheries knowledge base "
    "for farmers, students and researchers."
)

st.divider()

# Add knowledge
st.header("📚 Add Fisheries Knowledge")

with st.form("knowledge_form"):
    question = st.text_area("Enter fisheries question")

    answer = st.text_area("Enter scientific answer")

    category = st.selectbox(
        "Select category",
        [
            "Fish Health",
            "Water Quality",
            "Fish Breeding",
            "Fish Nutrition",
            "Pond Management",
            "Species Identification",
            "Other"
        ]
    )

    language = st.selectbox(
        "Answer language",
        ["English", "Hindi", "Both"]
    )

    source = st.text_input(
        "Scientific source or reference"
    )

    verified = st.checkbox(
        "This answer has been scientifically verified"
    )

    submitted = st.form_submit_button("Save Knowledge")

    if submitted:
        if question.strip() and answer.strip():
            cursor.execute(
                """INSERT INTO knowledge
                (question, answer, category, language, source, verified)
                VALUES (?, ?, ?, ?, ?, ?)""",
                (
                    question,
                    answer,
                    category,
                    language,
                    source,
                    int(verified)
                )
            )
            conn.commit()
            st.success("Knowledge saved successfully!")
        else:
            st.warning("Please enter both question and answer.")

st.divider()

# Search knowledge
st.header("🔍 Search Fisheries Knowledge")

search = st.text_input("Search a fisheries question")

cursor.execute(
    """SELECT id, question, answer, category, language,
       source, verified FROM knowledge ORDER BY id DESC"""
)

records = cursor.fetchall()

for record in records:
    if search.lower() in record[1].lower() or not search:
        with st.expander(record[1]):
            st.write("*Answer:*", record[2])
            st.write("*Category:*", record[3])
            st.write("*Language:*", record[4])
            st.write("*Source:*", record[5] or "Not provided")
            if record[6]:
                st.success("Scientifically verified")
            else:
                st.warning("Awaiting scientific verification")

st.divider()
st.caption("Matsya AI | Fisheries Knowledge Development Project")
# Delete duplicate or unwanted knowledge
st.divider()
st.header("🗑️ Manage and Delete Knowledge")

if records:
    selected_id = st.selectbox(
        "Select the entry you want to delete",
        options=[record[0] for record in records],
        format_func=lambda entry_id: next(
            f"ID {r[0]} - {r[1]}" for r in records if r[0] == entry_id
        )
    )

    if st.button("Delete Selected Entry"):
        cursor.execute(
            "DELETE FROM knowledge WHERE id = ?",
            (selected_id,)
        )
        conn.commit()
        st.success("Selected entry deleted successfully!")
        st.rerun()
else:
    st.info("No knowledge entries available.")
    # ==============================
# MATYSYA AI CHATBOT
# ==============================

st.divider()
st.header("🐟 Ask Matsya AI")

user_question = st.text_input(
    "Ask your fisheries question:",
    placeholder="Example: Why are fish coming to the water surface?"
)





# ==============================
# MATYSYA AI CHATBOT
# ==============================

st.divider()
st.header("🐟 Ask Matsya AI")

user_question = st.text_input(
    "Ask your fisheries question:",
    placeholder="Why are fish coming to the water surface?"
)

if st.button("Get Answer"):

    if user_question.strip():

        cursor.execute("""
            SELECT question, answer, verified
            FROM knowledge
        """)

        records = cursor.fetchall()

        search_question = " ".join(
            user_question.lower().split()
        )

        result = None

        # First: Exact question matching
        for record in records:
            saved_question = " ".join(
                record[0].lower().split()
            )

            if search_question == saved_question:
                result = record
                break

        # Second: Partial question matching
        if result is None:
            for record in records:
                saved_question = record[0].lower()

                if (search_question in saved_question or
                    saved_question in search_question):
                    result = record
                    break

        if result:
            st.success("Answer found in Matsya AI knowledge base")

            st.write(result[1])

            if result[2]:
                st.success("Scientifically verified")
            else:
                st.warning("Awaiting scientific verification")

        else:
            st.warning(
                "No matching answer found. "
                "Please check the saved question."
            )

    else:
        st.warning("Please enter a question.")