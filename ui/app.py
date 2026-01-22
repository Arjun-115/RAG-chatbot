import streamlit as st
import requests

ASK_API = "http://127.0.0.1:8000/ask"
INGEST_API = "http://127.0.0.1:8000/ingest"

st.set_page_config(page_title="RAG Chatbot", page_icon="🤖")

st.title("🤖 RAG-Powered Website Chatbot")
st.write("Ingest a website and ask questions based on its content.")

# -------------------------------
# 🔗 WEBSITE INGESTION SECTION
# -------------------------------
st.subheader("🔗 Ingest Website")

url_input = st.text_input(
    "Enter a website URL to ingest",
    placeholder="https://en.wikipedia.org/wiki/Artificial_intelligence"
)

if st.button("📥 Ingest Website"):
    if not url_input.strip():
        st.warning("Please enter a valid URL")
    else:
        with st.spinner("Ingesting website..."):
            response = requests.post(
                INGEST_API,
                json={"urls": [url_input]},
                timeout=120
            )

            if response.status_code == 200:
                st.success("✅ Website ingested successfully!")
                st.session_state.messages = []  # reset chat after ingestion
            else:
                st.error("❌ Ingestion failed")

st.divider()

# -------------------------------
# 💬 CHAT SECTION
# -------------------------------
st.subheader("💬 Ask Questions")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User input
user_input = st.chat_input("Ask your question...")

if user_input:
    # Show user message
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )
    with st.chat_message("user"):
        st.markdown(user_input)

    # Call backend
    with st.spinner("Thinking..."):
        response = requests.post(
            ASK_API,
            json={"question": user_input},
            timeout=60
        )

        if response.status_code == 200:
            data = response.json()
            answer = data.get("answer", "No answer")
            sources = data.get("sources", [])

            assistant_message = answer
            if sources:
                assistant_message += "\n\n**Sources:**\n"
                for src in set(sources):
                    assistant_message += f"- {src}\n"
        else:
            assistant_message = "❌ Error connecting to backend."

    # Show assistant message
    st.session_state.messages.append(
        {"role": "assistant", "content": assistant_message}
    )

    with st.chat_message("assistant"):
        st.markdown(assistant_message)
